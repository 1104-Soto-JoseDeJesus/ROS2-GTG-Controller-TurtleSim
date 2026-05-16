# Jose De Jesus Soto

## Project Overview

This project implements a simple go-to-goal controller using ROS 2. The controller subscribes to the turtle's current pose, calculates the distance and heading error to a target point, and publishes velocity commands to drive the turtle to the goal.

## Demo

The turtle drives to a target coordinate using closed-loop feedback control.
Default target:

x = 8.0
y = 8.0

Custom targets can also be passed through launch arguments.

## Features

- ROS 2 Python node using `rclpy`
- Pose subscriber
- Velocity publisher
- Fixed-rate control loop
- Adjustable goal position using ROS 2 parameters
- Launch file support
- Command-line configurable target coordinates
- Speed limiting for cleaner motion
- ROS graph visualization using `rqt_graph`

## Project Structure

```text
go_to_goal_ws/
├── src/
│   └── go_to_goal_controller/
│       ├── go_to_goal_controller/
│       │   ├── __init__.py
│       │   └── go_to_goal_node.py
│       ├── launch/
│       │   └── go_to_goal_launch.py
│       ├── package.xml
│       └── setup.py
├── README.md
└── .gitignore
```

## How It Works

The controller continuously receives the turtle's current pose from `/turtle1/pose`.

It calculates the position error:

error_x = goal_x - current_x
error_y = goal_y - current_y

Then it calculates the distance to the goal:

distance = sqrt(error_x² + error_y²)

It also calculates the desired heading angle:

desired_angle = atan2(error_y, error_x)

The heading error is calculated as:

angle_error = desired_angle - current_theta

The angle error is wrapped between `-pi` and `pi` so the turtle turns in the shortest direction.

The controller then publishes a velocity command:

linear velocity  = linear_gain × distance
angular velocity = angular_gain × angle_error

The turtle stops when it is within the distance tolerance of the target.

## Requirements
- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- turtlesim
- rqt_graph

## Build Instructions

Clone the repository and enter workspace:

cd go_to_goal_ws

Build the workspace:

colcon build

Source workspace:

source install/setup.bash

## Run the Project

Run with the default goal:

ros2 launch go_to_goal_controller go_to_goal_launch.py

Run with a custom goal:

ros2 launch go_to_goal_controller go_to_goal_launch.py goal_x:=2.0 goal_y:=9.0

Another example:

ros2 launch go_to_goal_controller go_to_goal_launch.py goal_x:=9.0 goal_y:=2.0

## Visualize the ROS Graph

In another terminal, source ROS 2 and the workspace:

source /opt/ros/jazzy/setup.bash
source install/setup.bash

Then run:

rqt_graph

The graph should show communication between:

/turtlesim
/go_to_goal_node
/turtle1/pose
/turtle1/cmd_vel

## Future Improvements

Possible future improvements include:

- Add multiple waypoints
- Add a graphical goal selector
- Add obstacle avoidance
- Replace `turtlesim` with a differential-drive robot simulation
- Port the controller to Gazebo or a real robot platform
