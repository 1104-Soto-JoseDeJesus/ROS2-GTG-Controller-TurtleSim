from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    goal_x = LaunchConfiguration('goal_x')
    goal_y = LaunchConfiguration('goal_y')
    linear_gain = LaunchConfiguration('linear_gain')
    angular_gain = LaunchConfiguration('angular_gain')

    return LaunchDescription([
        DeclareLaunchArgument(
            'goal_x',
            default_value='8.0',
            description='Target x position for the turtle'
        ),

        DeclareLaunchArgument(
            'goal_y',
            default_value='8.0',
            description='Target y position for the turtle'
        ),

        DeclareLaunchArgument(
            'linear_gain',
            default_value='1.0',
            description='Linear controller gain'
        ),

        DeclareLaunchArgument(
            'angular_gain',
            default_value='4.0',
            description='Angular controller gain'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim'
        ),

        Node(
            package='go_to_goal_controller',
            executable='go_to_goal_node',
            name='go_to_goal_node',
            parameters=[
                {'goal_x': goal_x},
                {'goal_y': goal_y},
                {'linear_gain': linear_gain},
                {'angular_gain': angular_gain},
                {'max_linear_speed': 2.0},
                {'max_angular_speed': 3.0},
                {'distance_tolerance': 0.1},
                {'control_rate': 10.0},
            ]
        )
    ])