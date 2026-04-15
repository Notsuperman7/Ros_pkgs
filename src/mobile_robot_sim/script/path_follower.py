#!/usr/bin/env python3

import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Imu
from std_msgs.msg import Bool
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from std_msgs.msg import String
import time


class PathFollower(Node):
    def __init__(self):
        super().__init__('path_follower')

        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(Odometry, '/mecanum_drive_controller/odometry', self.odom_cb, 10)
        self.create_subscription(Imu, '/imu', self.imu_cb, 10)
        self.create_subscription(Bool, '/avoidance_active', self.avoidance_cb, 10)
        
        self.arm_pub = self.create_publisher(JointTrajectory,'/arm_controller/joint_trajectory',10)
        self.timer = self.create_timer(0.05, self.control_loop)
        self.create_timer(1.0, self.raise_arm)
        
        self.x = 0.0
        self.y = 0.0
        self.yaw = 0.0
        
        self.odom_ready = False
        self.imu_ready = False

        self.avoidance_active = False
        self.was_paused = False

        self.start_x = 0.0
        self.start_y = 0.0
        self.start_yaw = 0.0
        self.prev_yaw = 0.0
        self.arc_turned = 0.0
        self.arc_radius = 0.7

        # Arc closed-loop control
        self.arc_center_x = 0.0
        self.arc_center_y = 0.0
        self.arc_radius_gain = 1.2
        self.arc_heading_gain = 1.0
        self.max_arc_angular = 0.8

        self.state = 'INIT'
        self.step_index = 0

        self.linear_speed = 0.60
        self.angular_speed = 0.30
        self.arc_linear_speed = 0.15

        self.dist_tol = 0.03
        self.yaw_tol = 0.05

        # From the track model, each U-turn is a half-circle with
        # centerline radius about 0.50 m.
        self.plan = [
            ('straight', 0.05),
            ('straight', 2.30),
            #('straight', 0.55),
            ('arc', -math.pi / 2.0, 0.55),
            ('straight', 0.20),
            ('arc', -math.pi / 2.0, 0.40), 


            ('straight', 2.35),#5
            ('straight', 0.55),
            ('arc', math.pi / 2.0, 0.55),
            ('straight', 0.20),
            ('arc', math.pi / 2.0, 0.40),
            

            ('straight', 2.35),
            ('straight', 0.55),
            ('arc', -math.pi / 2.0, 0.55),
            ('straight', 0.20),
            ('arc', -math.pi / 2.0, 0.40),
            

            ('straight', 2.30),#15
            ('arc', math.pi / 2.0, 0.55),
            ('straight', 0.20),
            ('arc', math.pi / 2.0, 0.40),
            

            ('straight', 2.25),
            ('arc', -math.pi / 2.0, 0.55),
            ('straight', 0.20),
            ('arc', -math.pi / 2.0, 0.40),

            ('straight', 2.45),#
        ]

        self.timer = self.create_timer(0.05, self.control_loop)
        self.get_logger().info('Path follower with centered arc control started')

    def odom_cb(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.odom_ready = True

    def imu_cb(self, msg):
        q = msg.orientation
        self.yaw = self.quaternion_to_yaw(q.x, q.y, q.z, q.w)
        self.imu_ready = True

    def avoidance_cb(self, msg):
        if msg.data and not self.avoidance_active:
            self.get_logger().info('Obstacle avoidance took control')
        elif not msg.data and self.avoidance_active:
            self.get_logger().info('Obstacle avoidance released control')
        self.avoidance_active = msg.data

    def raise_arm(self):
        msg = JointTrajectory()
        msg.joint_names = ['Arm_Joint']

        point = JointTrajectoryPoint()
        point.positions = [3.14]
        point.time_from_start.sec = 2

        msg.points.append(point)

        self.arm_pub.publish(msg)
        self.get_logger().info("Arm raised")
        

    def quaternion_to_yaw(self, x, y, z, w):
        siny_cosp = 2.0 * (w * z + x * y)
        cosy_cosp = 1.0 - 2.0 * (y * y + z * z)
        return math.atan2(siny_cosp, cosy_cosp)

    def normalize_angle(self, a):
        while a > math.pi:
            a -= 2.0 * math.pi
        while a < -math.pi:
            a += 2.0 * math.pi
        return a
    
    def set_point(self):

        if not hasattr(self, 'sent_setpoints'):
            self.sent_setpoints = set()

        if not hasattr(self, 'pause_start_time'):
            self.pause_start_time = None

        if self.step_index in [5, 15, 23]:

            if self.step_index not in self.sent_setpoints:
                self.get_logger().info(f'Reached set_point at step {self.step_index}')
                self.stop_robot()
                self.pause_start_time = time.time()
                self.sent_setpoints.add(self.step_index)
                return True

            if self.pause_start_time is not None:
                if time.time() - self.pause_start_time < 5.0:
                    self.stop_robot()
                    return True
                else:
                    
                    self.pause_start_time = None

        return False
        
    def publish_cmd(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.cmd_pub.publish(msg)

    def stop_robot(self):
        self.publish_cmd(0.0, 0.0)

    def start_step(self):
        if self.step_index >= len(self.plan):
            self.state = 'DONE'
            self.stop_robot()
            self.get_logger().info('Path finished')
            return
        
        action = self.plan[self.step_index][0]

        if action == 'straight':
            value = self.plan[self.step_index][1]
            self.start_x = self.x
            self.start_y = self.y
            self.start_yaw = self.yaw
            self.state = 'STRAIGHT'
            self.get_logger().info(f'Step {self.step_index + 1}: straight {value:.2f} m')

        elif action == 'turn':
            value = self.plan[self.step_index][1]
            self.start_yaw = self.yaw
            self.state = 'TURN'
            self.get_logger().info(f'Step {self.step_index + 1}: turn {value:.2f} rad')

        elif action == 'arc':
            angle = self.plan[self.step_index][1]
            radius = self.plan[self.step_index][2]

            self.start_yaw = self.yaw
            self.prev_yaw = self.yaw
            self.arc_turned = 0.0
            self.arc_radius = radius

            sign = 1.0 if angle > 0.0 else -1.0

            # Circle center is one radius to the left/right of robot heading
            self.arc_center_x = self.x - sign * radius * math.sin(self.yaw)
            self.arc_center_y = self.y + sign * radius * math.cos(self.yaw)

            self.state = 'ARC'
            self.get_logger().info(
                f'Step {self.step_index + 1}: arc angle={angle:.2f} rad radius={radius:.2f} m'
            )

    def control_loop(self):
        if not self.odom_ready or not self.imu_ready:
            self.stop_robot()
            return

        if self.avoidance_active:
            if not self.was_paused:
                self.stop_robot()
                self.was_paused = True
            return
        else:
            self.was_paused = False

        if self.state == 'INIT':
            self.start_step()
            return

        if self.state == 'DONE':
            self.stop_robot()
            return

        if self.state == 'STRAIGHT':
            value = self.plan[self.step_index][1]
            dist = math.sqrt((self.x - self.start_x) ** 2 + (self.y - self.start_y) ** 2)

            if dist >= value - self.dist_tol:
                self.stop_robot()
                self.step_index += 1
                self.state = 'INIT'
            else:
                error = self.normalize_angle(self.start_yaw - self.yaw)
                angular = 2.0 * error
                self.publish_cmd(self.linear_speed, angular)

        elif self.state == 'TURN':
            value = self.plan[self.step_index][1]
            turned = self.normalize_angle(self.yaw - self.start_yaw)
            error = self.normalize_angle(value - turned)

            if abs(error) <= self.yaw_tol:
                self.stop_robot()
                self.step_index += 1
                self.state = 'INIT'
            else:
                ang = self.angular_speed if error > 0.0 else -self.angular_speed
                self.publish_cmd(0.0, ang)

        elif self.state == 'ARC':
            target_angle = self.plan[self.step_index][1]
            sign = 1.0 if target_angle > 0.0 else -1.0

            delta = self.normalize_angle(self.yaw - self.prev_yaw)
            self.arc_turned += delta
            self.prev_yaw = self.yaw

            error = target_angle - self.arc_turned
            if abs(error) <= self.yaw_tol:
                self.stop_robot()
                self.step_index += 1
                self.state = 'INIT'
            else:
                linear = self.arc_linear_speed
                base_omega = sign * (linear / self.arc_radius)

                dx = self.x - self.arc_center_x
                dy = self.y - self.arc_center_y
                current_radius = math.sqrt(dx * dx + dy * dy)
                radial_error = current_radius - self.arc_radius

                angle_from_center = math.atan2(dy, dx)
                desired_heading = angle_from_center + sign * (math.pi / 2.0)
                heading_error = self.normalize_angle(desired_heading - self.yaw)

                omega = (
                    base_omega
                    + sign * self.arc_radius_gain * radial_error
                    + self.arc_heading_gain * heading_error
                )

                omega = max(-self.max_arc_angular, min(self.max_arc_angular, omega))

                self.publish_cmd(linear, omega)
                
        check_set_point = self.set_point()
        if check_set_point:
            return
    
    def command_callback_stop(self, msg: String):
        stop_command=msg.data
        if stop_command =="stop":
            self.stop_robot()
            raise SystemExit


def main(args=None):
    rclpy.init(args=args)
    node = PathFollower()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.stop_robot()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
