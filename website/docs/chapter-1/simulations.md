---
title: Simulation Guide
slug: /chapter-1/simulations
---

# Simulation Guide: Balancing a Simple Robot in Gazebo

This guide provides a conceptual, step-by-step process for setting up a simulation of a simple balancing robot in Gazebo, controlled by a ROS2 node. This exercise is designed to give you a practical feel for the concepts discussed in the "Physical AI Foundations" chapter.

## Prerequisites

Before you begin, ensure you have the following installed and configured:
- [ ] **ROS2 (Humble or newer)**: Follow the official ROS2 installation guide.
- [ ] **Gazebo (version compatible with your ROS2 distro)**: Gazebo is often installed as part of the `ros-<distro>-desktop` package.
- [ ] **Basic knowledge of Linux and command-line interfaces.**
- [ ] **A ROS2 workspace set up.**

## Conceptual Steps

### 1. Create a Simple Robot Model (URDF)

First, you need a model of your robot. For this guide, we'll imagine a simple two-wheeled balancing robot.

- **Create a URDF file** (e.g., `balancing_robot.urdf`) in a new ROS2 package (e.g., `my_robot_description`).
- **Define the links**:
    - A `chassis` link (the main body).
    - A `left_wheel` link.
    - A `right_wheel` link.
- **Define the joints**:
    - A `left_wheel_joint` connecting the `chassis` to the `left_wheel`.
    - A `right_wheel_joint` connecting the `chassis` to the `right_wheel`.
    - These joints should be of type `continuous` to allow for rotation.
- **Add an IMU sensor**: Add a sensor plugin to your URDF to simulate an Inertial Measurement Unit (IMU). This is crucial for providing feedback on the robot's orientation.

### 2. Launch the Robot in Gazebo

- **Create a ROS2 launch file** (e.g., `spawn_robot.launch.py`) to spawn your robot model in Gazebo.
- This launch file should:
    - Start the Gazebo simulation environment.
    - Load the URDF file into a `robot_state_publisher` node.
    - Spawn the robot model in Gazebo.

### 3. Implement the Balance Control Node

This is where the "intelligence" of your robot will reside.

- **Create a new ROS2 Python node** (e.g., `balance_controller.py`).
- **Subscribe to the IMU topic**: The node should subscribe to the topic where the IMU sensor is publishing data (e.g., `/imu`).
- **Implement a PID controller**:
    - The PID controller will take the robot's current tilt (from the IMU data) as input.
    - The setpoint for the controller will be the upright position (e.g., 0 degrees tilt).
    - The output of the PID controller will be a velocity command.
- **Publish velocity commands**: The node should publish the calculated velocity commands to a topic that controls the wheel joints (e.g., `/cmd_vel`).

### 4. Observe and Tune

- **Run your launch file**: This will start Gazebo and your control node.
- **Observe the robot's behavior**: Does it fall over immediately? Does it oscillate?
- **Tune the PID gains (`Kp`, `Ki`, `Kd`)**: This is an iterative process. Adjust the gains in your control node until the robot can balance itself.
    - A high `Kp` will provide a strong corrective force.
    - A high `Kd` will help dampen oscillations.
    - `Ki` can help correct for steady-state errors.

By completing this conceptual simulation, you will have implemented a basic feedback control loop, a cornerstone of Physical AI and robotics.
