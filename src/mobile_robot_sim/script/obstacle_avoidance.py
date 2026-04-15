#!/usr/bin/env python3

import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Range, LaserScan, Imu
from std_msgs.msg import Bool
from std_msgs.msg import String



class ObstacleAvoidanceNode(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance_node')

        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.avoidance_pub = self.create_publisher(Bool, '/avoidance_active', 10)

        self.create_subscription(Range, '/tof_front', self.tof_front_cb, 10)
        self.create_subscription(Range, '/tof_left', self.tof_left_cb, 10)
        self.create_subscription(Range, '/tof_right', self.tof_right_cb, 10)
        self.create_subscription(LaserScan, '/ir_left', self.ir_left_cb, 10)
        self.create_subscription(LaserScan, '/ir_right', self.ir_right_cb, 10)
        self.create_subscription(Imu, '/imu', self.imu_cb, 10)
        self.create_subscription(Odometry, '/mecanum_drive_controller/odometry', self.odom_cb, 10)

        self.sub_close = self.create_subscription(
            String,
            '/self_stop',
            self.command_callback_stop,
            10
        )
        
        self.tof_front = float('inf')
        self.tof_left = float('inf')
        self.tof_right = float('inf')
        self.ir_left = float('inf')
        self.ir_right = float('inf')

        self.last_tof_front_time = None
        self.last_tof_left_time = None
        self.last_tof_right_time = None
        self.last_ir_left_time = None
        self.last_ir_right_time = None

        self.current_yaw = 0.0
        self.imu_ready = False
        self.x = 0.0
        self.y = 0.0
        self.odom_ready = False

        self.state = 'FOLLOW_PATH'
        self.avoid_side = None
        self.original_yaw = 0.0
        self.target_yaw = 0.0

        self.step_start_x = 0.0
        self.step_start_y = 0.0

        self.forward_speed = 0.60
        self.turn_speed = 0.90

        # Detection thresholds
        self.front_threshold = 0.35
        self.side_trigger_threshold = 0.15
        self.sensor_timeout_sec = 0.7

        # Distances for the static box-avoidance maneuver
        self.side_step_distance = 0.80
        self.pass_distance = 1.25
        self.rejoin_distance = 0.90

        self.yaw_tolerance = 0.08

        # Dynamic/static classification parameters
        self.classify_wait_sec = 5.0
        self.clear_path_wait_sec = 0.5

        # Sensor-specific movement thresholds
        self.dynamic_change_threshold_front = 0.08
        self.dynamic_change_threshold_ir = 0.03
        self.dynamic_change_threshold_side_tof = 0.05

        # Classification snapshots
        self.classify_start_time = None
        self.clear_path_start_time = None

        self.initial_front_blocked = False
        self.initial_left_blocked = False
        self.initial_right_blocked = False

        self.initial_tof_front = float('inf')
        self.initial_tof_left = float('inf')
        self.initial_tof_right = float('inf')
        self.initial_ir_left = float('inf')
        self.initial_ir_right = float('inf')

        self.timer = self.create_timer(0.05, self.control_loop)

        self.publish_avoidance_state(False)
        self.get_logger().info('Obstacle avoidance node started')

    def now_seconds(self):
        return self.get_clock().now().nanoseconds / 1e9

    def age_ok(self, stamp):
        if stamp is None:
            return False
        return (self.now_seconds() - stamp) <= self.sensor_timeout_sec

    def normalize_angle(self, angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    def reached_yaw(self, goal):
        err = self.normalize_angle(goal - self.current_yaw)
        return abs(err) < self.yaw_tolerance

    def distance_from_step_start(self):
        dx = self.x - self.step_start_x
        dy = self.y - self.step_start_y
        return math.sqrt(dx * dx + dy * dy)

    def start_distance_step(self):
        self.step_start_x = self.x
        self.step_start_y = self.y

    def publish_cmd(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.cmd_pub.publish(msg)

    def stop_robot(self):
        self.publish_cmd(0.0, 0.0)

    def publish_avoidance_state(self, active):
        msg = Bool()
        msg.data = active
        self.avoidance_pub.publish(msg)

    def sanitize_range_value(self, value, range_min, range_max):
        if math.isnan(value) or math.isinf(value):
            return float('inf')
        if value < range_min or value > range_max:
            return float('inf')
        return value

    def get_scan_center(self, msg):
        if not msg.ranges:
            return float('inf')

        mid = len(msg.ranges) // 2
        value = msg.ranges[mid]

        if math.isnan(value) or math.isinf(value):
            return float('inf')
        if value < msg.range_min or value > msg.range_max:
            return float('inf')
        return value

    def quaternion_to_yaw(self, x, y, z, w):
        siny_cosp = 2.0 * (w * z + x * y)
        cosy_cosp = 1.0 - 2.0 * (y * y + z * z)
        return math.atan2(siny_cosp, cosy_cosp)

    def tof_front_cb(self, msg):
        self.tof_front = self.sanitize_range_value(msg.range, msg.min_range, msg.max_range)
        self.last_tof_front_time = self.now_seconds()

    def tof_left_cb(self, msg):
        self.tof_left = self.sanitize_range_value(msg.range, msg.min_range, msg.max_range)
        self.last_tof_left_time = self.now_seconds()

    def tof_right_cb(self, msg):
        self.tof_right = self.sanitize_range_value(msg.range, msg.min_range, msg.max_range)
        self.last_tof_right_time = self.now_seconds()

    def ir_left_cb(self, msg):
        self.ir_left = self.get_scan_center(msg)
        self.last_ir_left_time = self.now_seconds()

    def ir_right_cb(self, msg):
        self.ir_right = self.get_scan_center(msg)
        self.last_ir_right_time = self.now_seconds()

    def imu_cb(self, msg):
        q = msg.orientation
        self.current_yaw = self.quaternion_to_yaw(q.x, q.y, q.z, q.w)
        self.imu_ready = True

    def odom_cb(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y
        self.odom_ready = True

    def front_valid(self):
        return self.age_ok(self.last_tof_front_time) and math.isfinite(self.tof_front)

    def left_side_tof_valid(self):
        return self.age_ok(self.last_tof_left_time) and math.isfinite(self.tof_left)

    def right_side_tof_valid(self):
        return self.age_ok(self.last_tof_right_time) and math.isfinite(self.tof_right)

    def left_ir_valid(self):
        return self.age_ok(self.last_ir_left_time) and math.isfinite(self.ir_left)

    def right_ir_valid(self):
        return self.age_ok(self.last_ir_right_time) and math.isfinite(self.ir_right)

    def front_blocked(self):
        return self.front_valid() and self.tof_front < self.front_threshold

    def left_too_close(self):
        return self.left_ir_valid() and self.ir_left < self.side_trigger_threshold

    def right_too_close(self):
        return self.right_ir_valid() and self.ir_right < self.side_trigger_threshold

    def obstacle_detected(self):
        return self.front_blocked() or self.left_too_close() or self.right_too_close()

    def path_is_clear(self):
        return (not self.front_blocked()) and (not self.left_too_close()) and (not self.right_too_close())

    def choose_avoid_side(self):
        if self.left_too_close() and not self.right_too_close():
            return 'RIGHT'
        if self.right_too_close() and not self.left_too_close():
            return 'LEFT'

        left_score = self.tof_left if self.left_side_tof_valid() else float('inf')
        right_score = self.tof_right if self.right_side_tof_valid() else float('inf')

        if left_score >= right_score:
            return 'LEFT'
        return 'RIGHT'

    def start_classification(self):
        self.state = 'CLASSIFY_OBSTACLE'
        self.classify_start_time = self.now_seconds()
        self.clear_path_start_time = None

        self.initial_front_blocked = self.front_blocked()
        self.initial_left_blocked = self.left_too_close()
        self.initial_right_blocked = self.right_too_close()

        self.initial_tof_front = self.tof_front if self.front_valid() else float('inf')
        self.initial_tof_left = self.tof_left if self.left_side_tof_valid() else float('inf')
        self.initial_tof_right = self.tof_right if self.right_side_tof_valid() else float('inf')
        self.initial_ir_left = self.ir_left if self.left_ir_valid() else float('inf')
        self.initial_ir_right = self.ir_right if self.right_ir_valid() else float('inf')

        self.publish_avoidance_state(True)
        self.stop_robot()

        self.get_logger().info(
            'Obstacle detected -> classify | '
            f'front_blocked={self.initial_front_blocked} '
            f'left_blocked={self.initial_left_blocked} '
            f'right_blocked={self.initial_right_blocked} '
            f'| tof_front={self.initial_tof_front} '
            f'ir_left={self.initial_ir_left} '
            f'ir_right={self.initial_ir_right}'
        )

    def sensor_moved_or_disappeared(self, initial_value, current_value, threshold):
        if math.isfinite(initial_value) and not math.isfinite(current_value):
            return True
        if math.isfinite(initial_value) and math.isfinite(current_value):
            return abs(current_value - initial_value) > threshold
        return False

    def obstacle_is_dynamic(self):
        dynamic_reasons = []

        current_tof_front = self.tof_front if self.front_valid() else float('inf')
        current_tof_left = self.tof_left if self.left_side_tof_valid() else float('inf')
        current_tof_right = self.tof_right if self.right_side_tof_valid() else float('inf')
        current_ir_left = self.ir_left if self.left_ir_valid() else float('inf')
        current_ir_right = self.ir_right if self.right_ir_valid() else float('inf')

        if self.initial_front_blocked:
            if self.sensor_moved_or_disappeared(
                self.initial_tof_front, current_tof_front, self.dynamic_change_threshold_front
            ):
                dynamic_reasons.append(
                    f'front changed: {self.initial_tof_front} -> {current_tof_front}'
                )

        if self.initial_left_blocked:
            left_changed = self.sensor_moved_or_disappeared(
                self.initial_ir_left, current_ir_left, self.dynamic_change_threshold_ir
            )
            left_side_tof_changed = self.sensor_moved_or_disappeared(
                self.initial_tof_left, current_tof_left, self.dynamic_change_threshold_side_tof
            )
            if left_changed or left_side_tof_changed:
                dynamic_reasons.append(
                    f'left changed: ir {self.initial_ir_left} -> {current_ir_left}, '
                    f'tof {self.initial_tof_left} -> {current_tof_left}'
                )

        if self.initial_right_blocked:
            right_changed = self.sensor_moved_or_disappeared(
                self.initial_ir_right, current_ir_right, self.dynamic_change_threshold_ir
            )
            right_side_tof_changed = self.sensor_moved_or_disappeared(
                self.initial_tof_right, current_tof_right, self.dynamic_change_threshold_side_tof
            )
            if right_changed or right_side_tof_changed:
                dynamic_reasons.append(
                    f'right changed: ir {self.initial_ir_right} -> {current_ir_right}, '
                    f'tof {self.initial_tof_right} -> {current_tof_right}'
                )

        if dynamic_reasons:
            self.get_logger().info(
                'Classification result: dynamic | ' + ' | '.join(dynamic_reasons)
            )
            return True

        self.get_logger().info('Classification result: static')
        return False

    def start_dynamic_stop(self):
        self.state = 'STOP_FOR_DYNAMIC'
        self.clear_path_start_time = None
        self.publish_avoidance_state(True)
        self.stop_robot()
        self.get_logger().info('Dynamic obstacle detected -> robot remains stopped')

    def start_avoidance(self):
        self.publish_avoidance_state(True)
        self.original_yaw = self.current_yaw
        self.avoid_side = self.choose_avoid_side()

        if self.avoid_side == 'LEFT':
            self.target_yaw = self.normalize_angle(self.original_yaw + math.pi / 2.0)
        else:
            self.target_yaw = self.normalize_angle(self.original_yaw - math.pi / 2.0)

        self.state = 'TURN_1'
        self.get_logger().info(
            f'Start box avoidance | side={self.avoid_side} | '
            f'tof_front={self.tof_front} ir_left={self.ir_left} ir_right={self.ir_right}'
        )
        self.stop_robot()

    def finish_avoidance(self):
        self.state = 'FOLLOW_PATH'
        self.avoid_side = None
        self.publish_avoidance_state(False)
        self.stop_robot()
        self.get_logger().info('Avoidance finished -> path follower can continue')

    def go_forward_distance(self, distance_target):
        if self.distance_from_step_start() >= distance_target:
            self.stop_robot()
            return True
        self.publish_cmd(self.forward_speed, 0.0)
        return False

    def turn_toward_target(self):
        if self.reached_yaw(self.target_yaw):
            self.stop_robot()
            return True

        err = self.normalize_angle(self.target_yaw - self.current_yaw)
        ang = self.turn_speed if err > 0.0 else -self.turn_speed
        self.publish_cmd(0.0, ang)
        return False

    def control_loop(self):
        if not self.imu_ready or not self.odom_ready:
            return

        if self.state == 'FOLLOW_PATH':
            if self.obstacle_detected():
                self.start_classification()
            else:
                self.publish_avoidance_state(False)
            return

        if self.state == 'CLASSIFY_OBSTACLE':
            self.stop_robot()

            if self.path_is_clear():
                self.publish_avoidance_state(False)
                self.state = 'FOLLOW_PATH'
                self.get_logger().info('Obstacle cleared during classification -> FOLLOW_PATH')
                return

            if (self.now_seconds() - self.classify_start_time) >= self.classify_wait_sec:
                if self.obstacle_is_dynamic():
                    self.start_dynamic_stop()
                else:
                    self.start_avoidance()
            return

        if self.state == 'STOP_FOR_DYNAMIC':
            self.stop_robot()

            if self.path_is_clear():
                if self.clear_path_start_time is None:
                    self.clear_path_start_time = self.now_seconds()
                elif (self.now_seconds() - self.clear_path_start_time) >= self.clear_path_wait_sec:
                    self.publish_avoidance_state(False)
                    self.state = 'FOLLOW_PATH'
                    self.get_logger().info('Dynamic obstacle moved away -> FOLLOW_PATH')
            else:
                self.clear_path_start_time = None
            return

        if self.state == 'TURN_1':
            if self.turn_toward_target():
                self.start_distance_step()
                self.state = 'GO_1'
                self.get_logger().info('TURN_1 done -> GO_1')

        elif self.state == 'GO_1':
            if self.go_forward_distance(self.side_step_distance):
                self.target_yaw = self.original_yaw
                self.state = 'TURN_2'
                self.get_logger().info('GO_1 done -> TURN_2')

        elif self.state == 'TURN_2':
            if self.turn_toward_target():
                self.start_distance_step()
                self.state = 'GO_2'
                self.get_logger().info('TURN_2 done -> GO_2')

        elif self.state == 'GO_2':
            target = self.pass_distance
            if self.front_blocked():
                target = max(target, 0.35)

            if self.go_forward_distance(target):
                if self.avoid_side == 'LEFT':
                    self.target_yaw = self.normalize_angle(self.original_yaw - math.pi / 2.0)
                else:
                    self.target_yaw = self.normalize_angle(self.original_yaw + math.pi / 2.0)
                self.state = 'TURN_3'
                self.get_logger().info('GO_2 done -> TURN_3')

        elif self.state == 'TURN_3':
            if self.turn_toward_target():
                self.start_distance_step()
                self.state = 'GO_3'
                self.get_logger().info('TURN_3 done -> GO_3')

        elif self.state == 'GO_3':
            if self.go_forward_distance(self.rejoin_distance):
                self.target_yaw = self.original_yaw
                self.state = 'TURN_4'
                self.get_logger().info('GO_3 done -> TURN_4')

        elif self.state == 'TURN_4':
            if self.turn_toward_target():
                self.finish_avoidance()

        else:
            self.get_logger().warn(f'Unknown state: {self.state}, resetting')
            self.finish_avoidance()

    def command_callback_stop(self, msg: String):
        stop_command=msg.data
        if stop_command =="stop":
            self.stop_robot()
            raise SystemExit


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidanceNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.stop_robot()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
