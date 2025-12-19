---
id: 23
title: Actuators and Grippers
slug: /module-2/chapter-3-actuators
---

# Actuators and Grippers

## Objective and Learning Outcomes

### Objective
To understand the types and mechanisms of actuators and grippers in humanoid robots.

### Learning Outcomes
By the end of this chapter, you should be able to:
- [ ] Differentiate between electric, hydraulic, and pneumatic actuators.
- [ ] Explain the working principles of common grippers/end-effectors.
- [ ] Understand the impact of actuator characteristics on robot performance.

## Key Topics

### Types of Actuators

Actuators are the "muscles" of a robot, responsible for converting control signals into physical motion. In humanoid robotics, the choice of actuator type is critical, influencing the robot's power, speed, precision, and interaction capabilities. The three primary types of actuators are electric, hydraulic, and pneumatic.

#### Electric Actuators
-   **Principle**: Convert electrical energy into mechanical energy, typically using electric motors (DC motors, servo motors, stepper motors).
-   **Advantages**:
    -   High precision and controllability.
    -   Clean (no fluid leaks) and relatively quiet.
    -   Easy to integrate with electronic control systems.
    -   Good for tasks requiring precise positioning and smooth movements.
-   **Disadvantages**:
    -   Lower power-to-weight ratio compared to hydraulic/pneumatic for very high forces.
    -   Can overheat under heavy loads.
-   **Humanoid Application**: Commonly used for joints requiring high precision and compliance, such as in the arms, hands, and head, and for fine motor control.

#### Hydraulic Actuators
-   **Principle**: Use incompressible fluid (oil) under pressure to generate force and motion via cylinders or motors.
-   **Advantages**:
    -   Very high power-to-weight ratio; can generate immense forces.
    -   Fast response times for high-power applications.
-   **Disadvantages**:
    -   Require a hydraulic power unit (pump, reservoir, valves), making them bulky and heavy.
    -   Prone to leaks and messy.
    -   Less precise control than electric without complex systems.
    -   Noisy operation.
-   **Humanoid Application**: Traditionally used in larger, powerful robots like Boston Dynamics' Atlas for dynamic locomotion (jumping, running) and heavy lifting, where sheer force and speed are paramount.

#### Pneumatic Actuators
-   **Principle**: Use compressed air to generate linear or rotary motion.
-   **Advantages**:
    -   Relatively simple and inexpensive.
    -   Fast response.
    -   Clean (air leaks are not messy).
    -   Inherently compliant, making them suitable for safe human-robot interaction.
-   **Disadvantages**:
    -   Lower stiffness and precision compared to electric or hydraulic.
    -   Compressed air infrastructure required (compressor, tanks, valves).
    -   Less efficient than electric.
-   **Humanoid Application**: Used in applications requiring compliant motion or where a more "soft" interaction is desired, such as in some grippers or compliant joints in research prototypes.

The choice among these actuator types depends heavily on the specific requirements of the robot's design and its intended tasks. Often, a humanoid robot will employ a combination of actuator types to optimize performance across different parts of its body.

### Working Principles of Common Grippers/End-Effectors

Grippers, also known as end-effectors, are the parts of a robot that interact with objects in the environment. Their design and working principles are crucial for effective manipulation. In humanoid robots, grippers often aim to mimic the dexterity and adaptability of human hands.

Common types of grippers and their working principles include:

#### 1. Parallel Grippers
-   **Principle**: Consist of two "fingers" or jaws that move parallel to each other to grasp an object. They are typically actuated pneumatically or electrically.
-   **Operation**: The fingers close until they make contact with the object, applying a clamping force.
-   **Humanoid Relevance**: Simple parallel grippers are less common in advanced humanoids due to their limited dexterity, but the concept of parallel finger movement is fundamental in multi-fingered hands.

#### 2. Articulated/Multi-fingered Hands
-   **Principle**: Designed to closely resemble the human hand, featuring multiple fingers with several joints per finger. Each joint might be individually actuated (under-actuated hands have fewer actuators than DoF).
-   **Operation**: These hands can conform to the shape of various objects, enabling stable grasps even for irregularly shaped items. They rely on complex control algorithms to coordinate finger movements.
-   **Humanoid Relevance**: Essential for humanoid robots to perform dexterous manipulation tasks, use human tools, and interact with objects designed for human hands. Examples include the Shadow Hand or the Allegro Hand.

#### 3. Vacuum Grippers
-   **Principle**: Use suction cups to create a vacuum, adhering to flat, non-porous surfaces.
-   **Operation**: A vacuum pump removes air from the suction cup, creating a pressure differential that "sticks" the cup to the object.
-   **Humanoid Relevance**: Less common for general-purpose humanoids due to the specific surface requirements, but useful for handling flat items like panels or circuit boards if incorporated into a specialized hand.

#### 4. Compliant Grippers
-   **Principle**: Utilize flexible materials and passive compliance (e.g., elastic deformation) to adapt to object shapes rather than requiring complex active control for every finger joint.
-   **Operation**: The gripper naturally deforms around an object upon contact, distributing forces evenly and achieving a stable grasp with minimal sensing.
-   **Humanoid Relevance**: Increasing in popularity for humanoids due to their robustness, ability to handle fragile or variable objects, and potential for safer human-robot interaction.

The design of grippers for humanoid robots is an active area of research, continually seeking to balance dexterity, strength, robustness, and simplicity of control.

### Impact of Actuator Characteristics on Robot Performance

The choice and characteristics of actuators profoundly impact a robot's overall performance, especially for complex humanoid systems. Understanding this relationship is crucial for designing robots that can effectively perform their intended tasks.

Key characteristics and their impact:

1.  **Power/Torque Density**: This refers to the amount of power or torque an actuator can produce relative to its size and weight.
    -   *Impact*: High power density allows for more dynamic movements (e.g., jumping, running), greater payload capacity, and faster acceleration. Hydraulic actuators excel here, enabling robots like Atlas to perform impressive feats of agility and strength. Electric actuators, while improving, still lag in this aspect for high-force applications.

2.  **Speed**: The maximum velocity at which an actuator can move a joint.
    -   *Impact*: Faster actuators enable quicker reactions, more agile movements, and the ability to operate in dynamic environments. For humanoids, high joint speeds are necessary to mimic human-like agility and interact with fast-moving objects.

3.  **Precision and Accuracy**: How closely an actuator can achieve and maintain a desired position or force.
    -   *Impact*: High precision is critical for delicate manipulation, fine motor control (e.g., in hands), and stable balancing. Electric actuators generally offer superior precision due to their controllability, making them ideal for tasks requiring fine motor skills.

4.  **Stiffness/Compliance**: Stiffness is the resistance to deformation under load, while compliance is the ability to yield or deform.
    -   *Impact*: High stiffness is desirable for precise positioning and resisting external disturbances (e.g., maintaining a pose while holding a heavy object). However, high compliance is crucial for safe physical human-robot interaction and for adapting to uncertain environments (e.g., walking on uneven terrain, grasping fragile objects). Series Elastic Actuators (SEAs) are designed to offer controlled compliance by incorporating an elastic element, balancing both requirements.

5.  **Efficiency**: How much of the input energy is converted into useful mechanical work versus being lost as heat.
    -   *Impact*: High efficiency translates to longer battery life for mobile humanoids, reduced heat generation (simplifying cooling systems), and lower operating costs. Electric actuators are generally more efficient than hydraulic or pneumatic systems, especially at lower power levels.

6.  **Backdrivability**: The ease with which an external force can move an actuator in reverse (i.e., when it's not actively being driven).
    -   *Impact*: High backdrivability is important for compliant physical interaction with humans and the environment, allowing the robot to "give way" or respond passively to external forces. This enhances safety and can simplify control for certain tasks.

The integrated consideration of these actuator characteristics is fundamental to achieving the desired physical capabilities and intelligence in advanced humanoid robots.

## Required Examples

### Comparison of Actuator Types for Humanoid Joint Requirements

The diverse functional demands of a humanoid robot's various joints necessitate a careful selection of actuator types. No single actuator technology is optimal for all situations. Here's a conceptual comparison for different joint requirements:

1.  **Leg Joints (Hips, Knees, Ankles)**:
    -   **Requirements**: High torque for lifting and dynamic movements (running, jumping), robust force control for balance and interaction with the ground, and potentially high power-to-weight ratio.
    -   **Actuator Choice**:
        -   **Hydraulic**: Often preferred in highly dynamic and powerful robots (e.g., Boston Dynamics Atlas) for their superior power density and fast response, enabling rapid acceleration and impact absorption.
        -   **High-Power Electric**: Advances in electric motor technology (e.g., direct-drive motors, Series Elastic Actuators) are making them increasingly viable, offering better precision and efficiency, especially for sustained walking and fine balance adjustments.

2.  **Arm Joints (Shoulders, Elbows, Wrists)**:
    -   **Requirements**: High precision for manipulation, wide range of motion, moderate to high torque (depending on payload), and good backdrivability for safe human interaction.
    -   **Actuator Choice**:
        -   **Electric (Servo Motors, SEAs)**: Generally dominant due to their excellent precision, smooth control, and ease of integration. SEAs offer beneficial compliance for safer interaction and shock absorption.

3.  **Hand/Finger Joints**:
    -   **Requirements**: Very high precision, low torque for delicate object handling, high dexterity (many small joints), and often high backdrivability/compliance for adaptive grasping.
    -   **Actuator Choice**:
        -   **Electric (Miniature Servos, Micro-motors)**: Essential for fine motor control. Pneumatic or tendon-driven systems (actuated by larger electric motors in the forearm) can also be used to achieve compliance and reduce weight in the hand itself.

4.  **Head/Neck Joints**:
    -   **Requirements**: Smooth, precise movements for gaze control and human-like expression, low torque, and quiet operation.
    -   **Actuator Choice**:
        -   **Electric (Small Servo Motors)**: Ideal for these requirements due to their precision and quiet operation.

This illustrates a common strategy: leverage the strengths of different actuator technologies for different parts of the humanoid body to achieve optimal overall performance.

### Description of a Simple Parallel Gripper Mechanism

A parallel gripper is one of the simplest and most common types of end-effectors in robotics, often found in industrial settings but also conceptually foundational for more complex humanoid hands.

**Mechanism**:
The core mechanism involves two "fingers" or jaws that move in parallel towards and away from each other. This motion is typically driven by a single actuator (e.g., an electric motor or pneumatic cylinder) through a mechanical linkage.

**Working Principle**:
1.  **Actuation**: When the actuator is engaged, it applies force to a linkage system (e.g., a rack and pinion, wedge, or cam mechanism).
2.  **Finger Movement**: This linkage translates the actuator's linear or rotational motion into the parallel closing/opening motion of the gripper fingers.
3.  **Grasping**: The fingers close around an object until a preset force is achieved or the object is securely held between the fingers.
4.  **Holding**: The actuator maintains the clamping force, holding the object. Reversing the actuator's motion opens the gripper, releasing the object.

**Example**:
Imagine a simple parallel gripper with a rack and pinion mechanism. An electric motor rotates a pinion gear, which engages with two rack gears. Each rack gear is connected to one finger. As the pinion rotates, the racks (and thus the fingers) move linearly in parallel paths, closing or opening.

While simple parallel grippers lack the dexterity of multi-fingered humanoid hands, they are highly effective for grasping objects with parallel surfaces and are robust for repetitive tasks. They serve as an excellent starting point for understanding how actuators translate into purposeful manipulation.

## Exercises and Review Questions

1.  **Actuator Selection for Humanoid Legs**:
    You are designing a humanoid robot primarily for outdoor exploration over rough terrain, requiring high dynamic movements and robustness. Would you prioritize electric or hydraulic actuators for its legs? Justify your choice by discussing the trade-offs in power density, efficiency, and maintenance.
2.  **Gripper Design for Delicate Objects**:
    A humanoid robot needs to pick up delicate and irregularly shaped objects without damaging them. Which type of gripper (parallel, articulated/multi-fingered, vacuum, or compliant) would be most suitable, and what design considerations would be critical?
3.  **Impact of Actuator Stiffness**:
    Explain why both high stiffness and high compliance can be desirable characteristics in different parts or scenarios for a humanoid robot. Provide an example for each. How might Series Elastic Actuators (SEAs) attempt to bridge this gap?
4.  **Backdrivability in Human-Robot Collaboration**:
    Why is backdrivability an important characteristic for actuators in applications involving close physical human-robot collaboration? Give an example of a task where high backdrivability would be a safety feature.


## References

-   Siciliano, B., Khatib, O. (Eds.). (2016). *Springer Handbook of Robotics*. Springer. (Comprehensive resource with dedicated sections on actuators and grippers).
-   Tendulkar, M., & Hirani, J. (2018). *Review on Design of Robot Grippers*. International Journal of Engineering Research & Technology. (Review paper focusing on different gripper designs).
-   Pratt, J., & Williamson, M. M. (1995). *Series Elastic Actuators*. Proceedings of the IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). (Foundational paper on SEAs, still highly relevant for compliant actuation).
-   Boston Dynamics. (Technical Publications/Videos, 2015-2023). *Insights into Actuator Technology in Atlas and Spot*. (Real-world examples of hydraulic and electric actuator use in advanced robots).
-   Shadow Robot Company. (Documentation/Case Studies, 2017-2023). *The Shadow Dexterous Hand*. (Manufacturer documentation providing insights into multi-fingered gripper technology).
