#!/usr/bin/env python3

import math

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float64,String
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration


class MechanismCommandNode(Node):
    def __init__(self):
        super().__init__('second_mechanism_node')

        self.declare_parameter('open', 0.0)
        self.declare_parameter('close', 1.0)
        self.declare_parameter('up', 3.14)
        self.declare_parameter('down', 0.0)
        self.declare_parameter('move_time_sec', 1.0)

        self.open = float(self.get_parameter('open').value)
        self.close = float(self.get_parameter('close').value)
        self.up = float(self.get_parameter('up').value)
        self.down = float(self.get_parameter('down').value)
        self.move_time_sec=float(self.get_parameter('move_time_sec').value)

        self.pub_gripper = self.create_publisher(
            Float64,
            '/gripper_command',
            10
        )

        self.pub_arm = self.create_publisher(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            10
        )

        self.sub = self.create_subscription(
            String,
            '/mechanism_command',
            self.command_callback,
            10
        )

        self.sub_close = self.create_subscription(
            String,
            '/self_stop',
            self.command_callback_stop,
            10
        )

        self.get_logger().info('Gripper command node started. Listen on /mechanism_command')

    def command_callback_stop(self, msg: String):
        stop_command=msg.data
        if stop_command =="stop":
            raise SystemExit


    def command_callback(self, msg: String):
        command = msg.data
        if command=="up":
            arm_set= self.up
        
        if command=="down":
            arm_set= self.down

        if command=="open":
            gripper_set= Float64()
            gripper_set.data= self.open
            self.pub_gripper.publish(gripper_set)


        if command=="close":
            gripper_set= Float64()
            gripper_set.data= self.close
            self.pub_gripper.publish(gripper_set)

        if command=="down" or command=="up":

            traj = JointTrajectory()
            traj.joint_names = [
                'Arm_Joint'
            ]

            point = JointTrajectoryPoint()
            point.positions = [arm_set]

            sec = int(self.move_time_sec)
            nanosec = int((self.move_time_sec - sec) * 1e9)
            point.time_from_start = Duration(sec=sec, nanosec=nanosec)

            traj.points.append(point)
            self.pub_arm.publish(traj)

            self.get_logger().info(
                f'arm={arm_set:.3f}'
            )


def main(args=None):
    rclpy.init(args=args)
    node = MechanismCommandNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()