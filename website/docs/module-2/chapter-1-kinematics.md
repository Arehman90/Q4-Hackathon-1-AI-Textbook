---
id: 21
title: Introduction to Robotic Kinematics
slug: /module-2/chapter-1-kinematics
---

# Introduction to Robotic Kinematics

## Objective and Learning Outcomes

### Objective
To introduce fundamental concepts of robotic kinematics, including forward and inverse kinematics.

### Learning Outcomes
By the end of this chapter, you should be able to:
- [ ] Define forward and inverse kinematics.
- [ ] Understand degrees of freedom.
- [ ] Explain the Denavit-Hartenberg convention (conceptual).

## Key Topics

### Robot Configurations and Joint Types

### Define Forward and Inverse Kinematics

Kinematics in robotics deals with the study of motion without considering the forces that cause it. It's fundamentally about describing the position, velocity, and acceleration of robot parts. The two main problems in robot kinematics are forward kinematics and inverse kinematics.

**Forward Kinematics (FK)** is the process of calculating the position and orientation of the robot's end-effector (e.g., a gripper or tool) given the values of its joint angles or displacements. Imagine you have a robot arm with several segments connected by joints. If you know how much each joint is bent or extended, forward kinematics allows you to determine exactly where the hand of the robot is in space relative to its base. This is often a straightforward calculation using trigonometric functions and transformation matrices.

**Inverse Kinematics (IK)** is the reverse process. Given a desired position and orientation for the robot's end-effector, inverse kinematics calculates the required joint angles or displacements that the robot's joints must take to achieve that pose. This problem is significantly more complex than forward kinematics and can often have multiple solutions, no solutions, or be computationally intensive. For a human to pick up an object, their brain unconsciously solves an inverse kinematics problem to position their hand. For robots, this involves complex mathematical algorithms.

### Understand Degrees of Freedom (DoF)

Degrees of Freedom (DoF) refer to the number of independent parameters that define the configuration of a mechanical system. In simpler terms, for a robot, it's the number of independent ways it can move. Each joint on a robot typically contributes one degree of freedom (e.g., a rotary joint allows rotation about an axis, a prismatic joint allows linear translation).

A robot's DoF is crucial for determining its dexterity and its ability to perform tasks.
- A **single-link arm** might have 1 DoF, allowing it to move along an arc.
- A **human arm** is often simplified to 7 DoF (3 in the shoulder, 1 in the elbow, 3 in the wrist), enabling complex manipulation.
- A **humanoid robot** requires many DoF to mimic human movements, making its control system highly complex.

The more degrees of freedom a robot has, the more flexible and versatile it is. However, it also increases the complexity of its kinematic equations and control algorithms. Understanding the DoF is the first step in analyzing a robot's workspace (the reachable area of its end-effector) and its ability to avoid obstacles.

### Coordinate Frames and Transformation Matrices

To precisely describe the position and orientation of each link in a robot arm, we attach a coordinate frame to each link. When the robot moves, these frames move with their respective links. Describing the relationship between adjacent frames is key to understanding the robot's overall configuration. This is typically done using **Transformation Matrices**.

A transformation matrix (a 4x4 matrix) can represent both the rotation and translation from one coordinate frame to another. By multiplying these matrices sequentially from the robot's base to its end-effector, we can obtain the overall position and orientation of the end-effector relative to the base frame.

### Explain the Denavit-Hartenberg (D-H) Convention (Conceptual)

The Denavit-Hartenberg (D-H) convention is a standardized method for assigning coordinate frames to the links of a robot manipulator. It provides a systematic way to derive the kinematic equations (forward kinematics) for any serial-link robot. The D-H convention simplifies the process by defining four parameters for each link (or joint), which completely describe the spatial relationship between two adjacent link frames.

These four parameters are:
1.  **Link length (a)**: The distance between joint axes, measured along the common normal.
2.  **Link twist (α)**: The angle between joint axes, measured in a plane perpendicular to the common normal.
3.  **Joint distance (d)**: The distance between common normals, measured along the joint axis.
4.  **Joint angle (θ)**: The angle between common normals, measured in a plane perpendicular to the joint axis.

By consistently applying these parameters and deriving the transformation matrices for each link, one can systematically calculate the forward kinematics for even complex multi-joint robots. While the exact derivation is mathematically intensive, understanding that D-H provides a universal "language" for robot kinematics is key for analyzing and designing robotic systems.

## Required Examples

### Simple 2R Robot Arm Forward Kinematics Calculation

Consider a 2R planar robot arm, which means it has two revolute joints and operates in a 2D plane. Each link has a length, and each joint has an angle.

-   **Link 1**: Length `L1`, Joint 1 angle `θ1` (relative to the base).
-   **Link 2**: Length `L2`, Joint 2 angle `θ2` (relative to Link 1).

The coordinates of the end of Link 1 (`x1, y1`) can be calculated as:
`x1 = L1 * cos(θ1)`
`y1 = L1 * sin(θ1)`

The coordinates of the end of Link 2 (the end-effector, `xe, ye`) are found by adding the contribution of Link 2's position relative to Link 1, in the global coordinate system. The angle of Link 2 in the global frame is `θ1 + θ2`.

`xe = L1 * cos(θ1) + L2 * cos(θ1 + θ2)`
`ye = L1 * sin(θ1) + L2 * sin(θ1 + θ2)`

This simple example illustrates how, by knowing the link lengths and joint angles, we can determine the exact position of the robot's end-effector using forward kinematics.

## Exercises and Review Questions

1.  **Forward vs. Inverse Kinematics**:
    Explain the fundamental difference between forward and inverse kinematics. Provide a real-world example for each where a robot would need to use that kinematic solution.
2.  **Degrees of Freedom Impact**:
    Consider a robotic arm designed for a delicate surgery versus one designed for heavy industrial lifting. How might the desired number of degrees of freedom differ for these two applications, and why?
3.  **Denavit-Hartenberg Application**:
    Without delving into the mathematical details, conceptually explain why the Denavit-Hartenberg convention is useful in robotics. What problem does it aim to solve in the analysis of robot arms?
4.  **Kinematic Chains**:
    Imagine a humanoid robot is trying to grasp an object. Identify and describe at least two different kinematic chains that are involved in this action (e.g., from torso to fingertip).

## References

-   Siciliano, B., Khatib, O. (Eds.). (2016). *Springer Handbook of Robotics*. Springer. (A comprehensive reference, chapters on kinematics are highly relevant)
-   Murray, R. M., Li, Z., Sastry, S. S. (1994). *A Mathematical Introduction to Robotic Manipulation*. CRC Press. (Classic textbook, foundational for kinematics, though some newer approaches exist)
-   Spong, M. W., Hutchinson, S., Vidyasagar, M. (2006). *Robot Modeling and Control*. John Wiley & Sons. (Widely used textbook with clear explanations of kinematics)
-   Lynch, K. M., Park, F. C. (2017). *Modern Robotics: Mechanics, Planning, and Control*. Cambridge University Press. (Modern textbook available online, covers kinematics thoroughly with computational examples)
-   Gautam, A. et al. (2020). *Kinematics of Robotics Manipulators: A Review*. International Journal of Engineering Research & Technology. (Review paper providing an overview of recent advancements and applications in kinematics).
