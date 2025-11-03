from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Create launch description object
    ld = LaunchDescription()

    # Create the publisher node
    publisher_node = Node(
        package='colcon_pkg',
        executable='publisher',
        name='circle_publisher',
        output='screen'
    )

    # Create the subscriber node
    subscriber_node = Node(
        package='colcon_pkg',
        executable='subscriber',
        name='circle_subscriber',
        output='screen'
    )

    # Add both nodes to the launch description
    ld.add_action(publisher_node)
    ld.add_action(subscriber_node)

    return ld