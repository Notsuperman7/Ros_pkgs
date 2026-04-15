#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, TwistStamped


class CmdVelConverter(Node):
    def __init__(self):
        super().__init__('cmd_vel_converter')

        self.sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_callback,
            10
        )

        self.pub = self.create_publisher(
            TwistStamped,
            '/mecanum_drive_controller/reference',
            10
        )

        self.get_logger().info('cmd_vel converter started')

    def cmd_callback(self, msg):
        stamped_msg = TwistStamped()
        stamped_msg.header.stamp = self.get_clock().now().to_msg()
        stamped_msg.header.frame_id = 'base_link'

        stamped_msg.twist.linear.x = msg.linear.x
        stamped_msg.twist.linear.y = msg.linear.y
        stamped_msg.twist.linear.z = msg.linear.z

        stamped_msg.twist.angular.x = msg.angular.x
        stamped_msg.twist.angular.y = msg.angular.y
        stamped_msg.twist.angular.z = msg.angular.z

        self.pub.publish(stamped_msg)


def main(args=None):
    rclpy.init(args=args)
    node = CmdVelConverter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()