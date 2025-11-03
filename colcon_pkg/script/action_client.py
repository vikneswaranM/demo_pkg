#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from colcon_pkg.action import MoveTurtle  
from turtlesim.msg import Pose


class MoveTurtleClient(Node):

    def __init__(self):
        super().__init__('move_turtle_client')
        self._action_client = ActionClient(self, MoveTurtle, 'move_turtle')
        self._pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self._current_pose = None

    def pose_callback(self, msg):
        self._current_pose = msg

    def send_goal(self, x, y):
        self._action_client.wait_for_server()
        goal_msg = MoveTurtle.Goal()
        goal_msg.x = x
        goal_msg.y = y

        self.get_logger().info(f'Sending goal: x={x}, y={y}')
        self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        ).add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return

        self.get_logger().info('Goal accepted')
        goal_handle.get_result_async().add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Feedback: Distance moved = {feedback.distance_move:.2f}')

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: Success={result.success}, Total Distance={result.distance_move:.2f}')
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    client = MoveTurtleClient()
    client.send_goal(x=5.0, y=5.0)
    rclpy.spin(client)


if __name__ == '__main__':
    main()
