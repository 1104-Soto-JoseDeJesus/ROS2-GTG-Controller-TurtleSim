import math

import rclpy
from rclpy.node import Node

from turtlesim.msg import Pose
from geometry_msgs.msg import Twist


class GoToGoalNode(Node):
    def __init__(self):
        super().__init__('go_to_goal_node')

        # Declare ROS 2 parameters
        self.declare_parameter('goal_x', 8.0)
        self.declare_parameter('goal_y', 8.0)
        self.declare_parameter('linear_gain', 1.0)
        self.declare_parameter('angular_gain', 4.0)
        self.declare_parameter('max_linear_speed', 2.0)
        self.declare_parameter('max_angular_speed', 3.0)
        self.declare_parameter('distance_tolerance', 0.1)
        self.declare_parameter('control_rate', 10.0)

        # Read ROS 2 parameters
        self.goal_x = self.get_parameter('goal_x').value
        self.goal_y = self.get_parameter('goal_y').value
        self.linear_gain = self.get_parameter('linear_gain').value
        self.angular_gain = self.get_parameter('angular_gain').value
        self.max_linear_speed = self.get_parameter('max_linear_speed').value
        self.max_angular_speed = self.get_parameter('max_angular_speed').value
        self.distance_tolerance = self.get_parameter('distance_tolerance').value
        self.control_rate = self.get_parameter('control_rate').value

        # Store the latest pose here
        self.current_pose = None

        # Used so we only print "Goal reached!" once
        self.goal_reached = False

        # Used to reduce how often we print controller data
        self.log_counter = 0

        self.pose_subscriber = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        self.velocity_publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        timer_period = 1.0 / self.control_rate
        self.control_timer = self.create_timer(timer_period, self.control_loop)

        self.get_logger().info('Go-to-goal controller has started.')
        self.get_logger().info(f'Goal: x={self.goal_x}, y={self.goal_y}')
        self.get_logger().info(f'Control rate: {self.control_rate} Hz')

    def pose_callback(self, msg):
        self.current_pose = msg

    def clamp(self, value, minimum, maximum):
        return max(min(value, maximum), minimum)

    def control_loop(self):
        # Do nothing until we have received the first pose message
        if self.current_pose is None:
            return

        pose = self.current_pose
        velocity_msg = Twist()

        # Difference between goal and current position
        error_x = self.goal_x - pose.x
        error_y = self.goal_y - pose.y

        # Distance to goal
        distance = math.sqrt(error_x ** 2 + error_y ** 2)

        # Desired heading angle
        desired_angle = math.atan2(error_y, error_x)

        # Heading error
        angle_error = desired_angle - pose.theta

        # Wrap angle error to stay between -pi and pi
        angle_error = math.atan2(math.sin(angle_error), math.cos(angle_error))

        if distance > self.distance_tolerance:
            self.goal_reached = False

            linear_speed = self.linear_gain * distance
            angular_speed = self.angular_gain * angle_error

            velocity_msg.linear.x = self.clamp(
                linear_speed,
                0.0,
                self.max_linear_speed
            )

            velocity_msg.angular.z = self.clamp(
                angular_speed,
                -self.max_angular_speed,
                self.max_angular_speed
            )

            # Print only once every 10 control loops
            self.log_counter += 1
            if self.log_counter >= 10:
                self.get_logger().info(
                    f'Distance: {distance:.2f}, Angle error: {angle_error:.2f}, '
                    f'Linear: {velocity_msg.linear.x:.2f}, Angular: {velocity_msg.angular.z:.2f}'
                )
                self.log_counter = 0

        else:
            velocity_msg.linear.x = 0.0
            velocity_msg.angular.z = 0.0

            if not self.goal_reached:
                self.get_logger().info('Goal reached!')
                self.goal_reached = True

        self.velocity_publisher.publish(velocity_msg)


def main(args=None):
    rclpy.init(args=args)

    node = GoToGoalNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()