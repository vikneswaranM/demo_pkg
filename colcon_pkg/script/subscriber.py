#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CircleSubscriber(Node):
    def __init__(self):
        super().__init__('circle_subscriber')
        self.subscription = self.create_subscription(
            Twist,
            '/turtle1/cmd_vel',
            self.listener_callback,
            10
        )
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f"Received -> linear.x: {msg.linear.x:.2f}, angular.z: {msg.angular.z:.2f}")

    def get_log(self):
        self.get_logger().info("Fetching logs...")
        # Add logic to fetch and process logs here
        self.get_logger().info("Logs fetched successfully.")

def main(args=None):
    rclpy.init(args=args)
    node = CircleSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()