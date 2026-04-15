#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool,String
import subprocess

class StartStopNode(Node):
    def __init__(self):
        super().__init__('start_stop_node')
        # We still keep a list to know IF nodes were started by us
        self.nodes_running = False

        self.stop_pub = self.create_publisher(String, '/self_stop', 10)
        self.path_stop_pub = self.create_publisher(Bool, '/avoidance_active',10)
        self.command_sub = self.create_subscription(
            String, 
            '/start_stop', 
            self.command_callback, 
            10
        )
        self.get_logger().info("Soft-Stop Manager Online.")

    def launch_node(self, package, executable):
        command = ['ros2', 'run', package, executable]
        try:
            # We don't need start_new_session anymore since we aren't killing groups
            subprocess.Popen(command) 
            self.get_logger().info(f"Launched {executable}")
        except Exception as e:
            self.get_logger().error(f"Failed to launch {executable}: {e}")

    def command_callback(self, msg: String):
        command = msg.data.lower()
        
        if command == "stop":
            # Just broadcast the message. 
            # Nodes that need to run one last line will do so before exiting.
            if rclpy.ok():
                path_stop = Bool()
                path_stop.data = True
                self.path_stop_pub.publish(path_stop)
                
                stop_msg = String()
                stop_msg.data = "stop"
                self.stop_pub.publish(stop_msg)
                self.get_logger().info("Sent Soft-Stop signal to all nodes.")
            
            self.nodes_running = False

        elif command == "start":
            if not self.nodes_running:
                self.launch_node('mobile_robot_sim', 'second_mechanism.py')
                self.launch_node('mobile_robot_sim', 'gripper_command_node.py')
                self.launch_node('mobile_robot_sim', 'path_follower.py')
                self.launch_node('mobile_robot_sim', 'obstacle_avoidance.py')
                self.nodes_running = True
            else:
                self.get_logger().warn("Nodes are already active.")

def main(args=None):
    rclpy.init(args=args)
    node = StartStopNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        # We don't call trigger_system_stop here anymore to avoid 
        # the "Invalid Context" error during Ctrl+C.
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()