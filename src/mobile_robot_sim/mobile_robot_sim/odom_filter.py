#!/usr/bin/env python3

import math
from geometry_msgs.msg import Quaternion
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry


class OdomFilter(Node):
    def __init__(self):
        super().__init__('odom_filter')

        self.sub = self.create_subscription(
            Odometry,
            '/odometry/filtered',
            self.callback,
            10
        )

        self.pub = self.create_publisher(
            Odometry,
            '/odometry/filtered_clean',
            10
        )

        self.threshold_pos = 0.001   # 1 mm
        self.threshold_lin = 0.001   # m/s
        self.threshold_ang = 0.001   # rad/s

        self.threshold_yaw = 0.001   # rad
        self.alpha_yaw = 0.2
        self.prev_yaw = 0.0

        self.alpha_pos = 0.2
        self.alpha_vel = 0.2
        self.alpha_ang = 0.2

        self.prev_x = 0.0
        self.prev_y = 0.0
        self.prev_z = 0.0

        self.prev_vx = 0.0
        self.prev_vy = 0.0
        self.prev_vz = 0.0

        self.prev_wz = 0.0

        self.get_logger().info("Odom filter started")

    def apply_deadband(self, value, threshold):
        return 0.0 if abs(value) < threshold else value

    def low_pass(self, current, previous, alpha):
        return alpha * current + (1.0 - alpha) * previous
    
    def quaternion_to_yaw(self, q):
        siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        return math.atan2(siny_cosp, cosy_cosp)

    def yaw_to_quaternion(self, yaw):
        q = Quaternion()
        q.x = 0.0
        q.y = 0.0
        q.z = math.sin(yaw / 2.0)
        q.w = math.cos(yaw / 2.0)
        return q

    def normalize_angle(self, angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    def callback(self, msg):
        # position
        x = self.apply_deadband(msg.pose.pose.position.x, self.threshold_pos)
        y = self.apply_deadband(msg.pose.pose.position.y, self.threshold_pos)
        z = self.apply_deadband(msg.pose.pose.position.z, self.threshold_pos)

        x = self.low_pass(x, self.prev_x, self.alpha_pos)
        y = self.low_pass(y, self.prev_y, self.alpha_pos)
        z = self.low_pass(z, self.prev_z, self.alpha_pos)

        # deadband again after smoothing
        x = self.apply_deadband(x, self.threshold_pos)
        y = self.apply_deadband(y, self.threshold_pos)
        z = self.apply_deadband(z, self.threshold_pos)

        self.prev_x = x
        self.prev_y = y
        self.prev_z = z

        msg.pose.pose.position.x = round(x, 3)
        msg.pose.pose.position.y = round(y, 3)
        msg.pose.pose.position.z = round(z, 3)

        # linear velocity
        vx = self.apply_deadband(msg.twist.twist.linear.x, self.threshold_lin)
        vy = self.apply_deadband(msg.twist.twist.linear.y, self.threshold_lin)
        vz = self.apply_deadband(msg.twist.twist.linear.z, self.threshold_lin)

        vx = self.low_pass(vx, self.prev_vx, self.alpha_vel)
        vy = self.low_pass(vy, self.prev_vy, self.alpha_vel)
        vz = self.low_pass(vz, self.prev_vz, self.alpha_vel)

        vx = self.apply_deadband(vx, self.threshold_lin)
        vy = self.apply_deadband(vy, self.threshold_lin)
        vz = self.apply_deadband(vz, self.threshold_lin)

        self.prev_vx = vx
        self.prev_vy = vy
        self.prev_vz = vz

                
        msg.twist.twist.linear.x = round(vx, 4)
        msg.twist.twist.linear.y = round(vy, 4)
        msg.twist.twist.linear.z = round(vz, 4)

        # angular velocity
        wz = self.apply_deadband(msg.twist.twist.angular.z, self.threshold_ang)
        wz = self.low_pass(wz, self.prev_wz, self.alpha_ang)
        wz = self.apply_deadband(wz, self.threshold_ang)

        self.prev_wz = wz

        msg.twist.twist.angular.z = round(wz,3)

        # orientation -> filter yaw only
        yaw = self.quaternion_to_yaw(msg.pose.pose.orientation)

        # filter delta yaw instead of raw jumpy angle
        yaw_error = self.normalize_angle(yaw - self.prev_yaw)
        yaw_error = self.apply_deadband(yaw_error, self.threshold_yaw)

        yaw_filtered = self.normalize_angle(
            self.prev_yaw + self.low_pass(yaw_error, 0.0, self.alpha_yaw)
        )

        yaw_filtered = self.apply_deadband(yaw_filtered, self.threshold_yaw)
        yaw_filtered = round(yaw_filtered, 4)

        self.prev_yaw = yaw_filtered
        msg.pose.pose.orientation = self.yaw_to_quaternion(yaw_filtered)

        q = msg.pose.pose.orientation

        q.x = round(q.x, 4)
        q.y = round(q.y, 4)
        q.z = round(q.z, 4)
        q.w = round(q.w, 4)

        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = OdomFilter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()