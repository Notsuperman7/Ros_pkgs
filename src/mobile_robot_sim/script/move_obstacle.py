#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from ros_gz_interfaces.srv import SetEntityPose


class MoveObstacle(Node):
    def __init__(self):
        super().__init__('move_obstacle')

        self.cli = self.create_client(SetEntityPose, '/world/default/set_pose')

        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /world/default/set_pose ...')

        self.x = -3.5          
        self.y = 0.0           
        self.z = 0.15          
        self.step = 0.01      
        self.direction = 1    

        self.timer = self.create_timer(0.05, self.update_pose)

    def update_pose(self):
        self.x += self.direction * self.step

        if self.x >= 3.5:
            self.direction = -1
        elif self.x <= -3.5:
            self.direction = 1

        req = SetEntityPose.Request()
        req.entity.name = 'moving_obstacle'

        req.pose.position.x = self.x
        req.pose.position.y = self.y
        req.pose.position.z = self.z

        req.pose.orientation.x = 0.0
        req.pose.orientation.y = 0.0
        req.pose.orientation.z = 0.0
        req.pose.orientation.w = 1.0

        self.cli.call_async(req)


def main():
    rclpy.init()
    node = MoveObstacle()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()