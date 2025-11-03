#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from colcon_pkg.action import MoveTurtle
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
import math


class MoveTurtleServer(Node):
    def __init__(self):
        super().__init__('move_turtle_server')
        self._action_server = ActionServer(
            self,
            MoveTurtle,
            'move_turtle',
            self.execute_callback
        )
        self._current_pose = None
        self._pose_sub = self.create_subscription(
            Pose, 
            '/turtle1/pose', 
            self.pose_callback, 
            10
        )
        self._cmd_vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def pose_callback(self, msg):
        self._current_pose = msg

    def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal...')
        
        goal = goal_handle.request
        feedback_msg = MoveTurtle.Feedback()
        
        total_distance = 0.0
        tolerance = 0.1  # Distance tolerance for reaching goal
        
        while rclpy.ok():
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Goal canceled')
                return MoveTurtle.Result()
            
            if not self._current_pose:
                rclpy.spin_once(self, timeout_sec=0.1)
                continue
            
            current_x = self._current_pose.x
            current_y = self._current_pose.y
            
            # Calculate distance to goal
            distance_to_goal = math.sqrt(
                (goal.x - current_x)**2 + (goal.y - current_y)**2
            )
            
            # Check if goal is reached
            if distance_to_goal < tolerance:
                break
            
            # Calculate angle to goal
            angle_to_goal = math.atan2(goal.y - current_y, goal.x - current_x)
            current_angle = self._current_pose.theta
            
            # Calculate angle difference
            angle_diff = angle_to_goal - current_angle
            
            # Normalize angle difference to [-π, π]
            while angle_diff > math.pi:
                angle_diff -= 2 * math.pi
            while angle_diff < -math.pi:
                angle_diff += 2 * math.pi
            
            # Create twist message
            twist = Twist()
            
            # If not facing goal, turn first
            if abs(angle_diff) > 0.1:  # 0.1 rad tolerance
                twist.angular.z = 0.5 if angle_diff > 0 else -0.5
            else:
                # Move towards goal
                twist.linear.x = 0.5
            
            self._cmd_vel_pub.publish(twist)
            
            # Update feedback
            total_distance += 0.05  # Approximate distance moved per iteration
            feedback_msg.distance_move = total_distance
            goal_handle.publish_feedback(feedback_msg)
            
            # Small delay
            rclpy.spin_once(self, timeout_sec=0.1)
        
        # Stop the turtle
        stop_twist = Twist()
        self._cmd_vel_pub.publish(stop_twist)
        
        goal_handle.succeed()
        
        result = MoveTurtle.Result()
        result.success = True
        result.distance_move = total_distance
        
        self.get_logger().info('Goal completed successfully')
        return result


def main(args=None):
    rclpy.init(args=args)
    server = MoveTurtleServer()
    rclpy.spin(server)


if __name__ == '__main__':
    main()
