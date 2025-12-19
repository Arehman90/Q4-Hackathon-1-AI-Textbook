---
id: 45
title: Human-Robot Interaction and Safety
slug: /module-4/chapter-5-human-robot-interaction-safety
---

# Human-Robot Interaction and Safety

## Objective and Learning Outcomes

### Objective
To discuss the principles and challenges of safe and effective interaction between humans and robots.

### Learning Outcomes
By the end of this chapter, you should be able to:
- [ ] Identify key safety considerations in human-robot interaction (HRI).
- [ ] Understand different modes of HRI (e.g., physical, social).
- [ ] Explain the role of perception and compliant control in safe HRI.

## Key Topics

### Key Safety Considerations in Human-Robot Interaction (HRI)

As robots, particularly humanoids, move from structured industrial settings into our daily lives (homes, hospitals, public spaces), ensuring their safe interaction with humans becomes paramount. Human-Robot Interaction (HRI) safety is a multi-faceted challenge, spanning both physical and psychological aspects.

#### 1. Physical Safety
-   **Collision Avoidance and Response**: The robot must be able to detect and avoid both static and dynamic obstacles, especially humans. In the event of an unavoidable collision, it must react in a way that minimizes potential harm (e.g., by stopping, yielding, or using compliant joints).
-   **Force and Speed Limiting**: Robot movements, especially in collaborative tasks, should be controlled to limit the forces and speeds exerted on the environment and on humans.
-   **Mechanical Design**: The robot's physical design should minimize pinch points, sharp edges, and other potential hazards. Lightweight materials and compliant actuators can also enhance physical safety.
-   **Fail-Safe Mechanisms**: The robot must have robust fail-safe mechanisms that activate in case of power failure, sensor malfunction, or software errors, bringing it to a safe stop.

#### 2. Psychological Safety
-   **Predictability and Legibility**: The robot's actions should be predictable and its intentions clear (legible) to humans. This allows people to anticipate the robot's movements and feel comfortable interacting with it.
-   **Social Appropriateness**: The robot's behavior should adhere to social norms and expectations to avoid causing discomfort, anxiety, or confusion.
-   **Transparency**: The robot should be able to communicate its state, intentions, and limitations to users in an understandable way.

#### 3. Task-Related Safety
-   **Task Execution**: The robot must perform its tasks reliably and without causing damage to property or harm to humans.
-   **Error Handling**: The robot must be able to detect and recover from errors gracefully, seeking human assistance when needed.

#### 4. Data Privacy and Security
-   **Data Protection**: Robots equipped with cameras, microphones, and other sensors collect vast amounts of data about their environment and the people in it. This data must be protected from unauthorized access and misuse.
-   **Cybersecurity**: The robot's control system must be secure from hacking or malicious attacks that could cause it to behave dangerously.

Ensuring safety in HRI requires a holistic approach, combining careful mechanical design, robust perception, intelligent control, and clear communication strategies.

### Modes of HRI: Physical and Social Interaction

#### 1. Physical Human-Robot Interaction (pHRI)
-   **Definition**: Involves direct physical contact between a human and a robot. This is common in collaborative robotics ("cobots") and assistive applications.
-   **Key Aspects**:
    -   **Safety**: pHRI places the highest demands on physical safety, requiring compliant actuation, precise force control, and reliable collision detection and response.
    -   **Collaboration**: Robots and humans can work together on tasks, such as co-manipulating heavy objects or handing tools to each other.
    -   **Assistance**: Robots can provide physical support, for example, assisting a person with mobility or lifting a patient in a healthcare setting.
-   **Humanoid Relevance**: Essential for humanoids designed to work alongside people in shared spaces, performing tasks that require physical contact.

#### 2. Social Human-Robot Interaction (sHRI)
-   **Definition**: Involves non-physical interaction, focusing on communication, social cues, and emotional engagement. The goal is to make interaction more natural, intuitive, and comfortable for humans.
-   **Key Aspects**:
    -   **Communication**: Can be verbal (speech synthesis and recognition) or non-verbal (gestures, body language, facial expressions).
    -   **Social Cues**: Robots designed for sHRI often use gaze, head orientation, and gestures to convey their attention and intent, making their behavior more legible and socially acceptable.
    -   **Emotional Expression**: Some robots are designed to express and/or recognize emotions, which can be important in applications like companionship or therapy.
-   **Humanoid Relevance**: Extremely important for humanoid robots, as their human-like form creates strong expectations of social behavior. Effective sHRI is crucial for building trust and ensuring smooth collaboration in social settings.

#### The Interplay of Physical and Social HRI
For many humanoid applications, physical and social interaction are deeply intertwined. For example:
-   A robot handing an object to a person (a physical task) must also use social cues (gaze, gesture) to signal its intent and ensure a smooth handover.
-   A robot providing physical assistance must be able to communicate its actions and respond to the human's verbal and non-verbal feedback.

Successful HRI design for humanoid robots requires a careful consideration of both physical safety and social intelligence, ensuring that the robot is not only safe to be around but also intuitive and comfortable to interact with.

### Role of Perception and Compliant Control in Safe HRI

Achieving safe Human-Robot Interaction (HRI), especially physical HRI, relies heavily on two key technological enablers: robust perception and compliant control.

#### 1. The Role of Perception in Safe HRI
Perception allows the robot to be aware of its surroundings, particularly the presence, state, and intentions of humans. This awareness is fundamental to proactive safety.

-   **Human Detection and Tracking**: Using cameras, depth sensors, and Lidar, the robot can detect the presence of humans, track their movements, and maintain a safe distance.
-   **Pose Estimation and Gesture Recognition**: By analyzing human posture and gestures, the robot can infer human intent. For example, recognizing that a person is reaching for an object allows the robot to anticipate the action and avoid collision.
-   **Gaze Tracking**: Understanding where a person is looking provides valuable social cues about their focus of attention, enabling smoother and more predictable collaboration.
-   **Force and Contact Sensing**: Tactile and force-torque sensors allow the robot to detect physical contact, measure interaction forces, and react appropriately (e.g., stopping or yielding upon unexpected contact).

#### 2. The Role of Compliant Control in Safe HRI
Compliance refers to the ability of a robot to yield or deform in response to external forces. In contrast to rigid, position-controlled robots, compliant robots can absorb impacts and move more "softly," making them inherently safer for physical interaction.

-   **Passive Compliance**: This is achieved through mechanical design, such as using springs or other elastic elements in the robot's joints (e.g., Series Elastic Actuators - SEAs). This allows the joint to "give way" upon impact.
-   **Active Compliance**: This is achieved through control algorithms. The robot uses force/torque sensors to measure interaction forces and then adjusts its motor commands to achieve a desired level of compliance.
    -   **Impedance Control**: The robot is programmed to behave like a mass-spring-damper system, allowing its stiffness and damping to be adjusted based on the task. For example, high stiffness for precise positioning, low stiffness for safe interaction.
    -   **Admittance Control**: Similar to impedance control, but it regulates the robot's motion in response to measured forces.

**The Synergy of Perception and Compliant Control**:
Safe and effective HRI emerges from the tight integration of perception and compliant control. For instance:
-   Perception can detect that a human is nearby, prompting the control system to reduce the robot's speed and increase its compliance.
-   During a collaborative task, perception tracks the human's movements, while compliant control allows the robot to respond smoothly to the human's physical guidance.
-   If perception fails to detect an imminent collision, compliant control can mitigate the severity of the impact.

By combining the ability to "see" and "feel" (perception) with the ability to "yield" and "give way" (compliant control), robots can transition from operating in isolated cages to safely and effectively coexisting and collaborating with humans in shared environments.

## Examples

### Collaborative Robot (Cobot) in an Assembly Line

A collaborative robot, or "cobot," is designed to work safely alongside humans in a shared workspace. A common example is a cobot assisting a human worker in an electronics assembly line.

**Scenario**: A cobot is tasked with picking up delicate electronic components and handing them to a human worker, who then performs a complex insertion task.

**Safety Features in Action**:
1.  **Force Sensing and Limiting**: The cobot is equipped with force-torque sensors at its joints. If it encounters an unexpected obstacle (e.g., the human's hand moves into its path), the sensors detect the increase in force, and the robot immediately stops or moves away. The control system is designed to limit the robot's force and speed to safe levels.
2.  **Compliant Control**: The cobot uses compliant control to ensure a "soft" touch. When handing a component, it doesn't just move to a fixed position; it moves until it feels a gentle force indicating the human has taken the component, and then it releases.
3.  **Vision and Perception**: A camera system continuously monitors the workspace. It identifies the human worker, tracks their hands, and ensures the robot's movements are coordinated and safe. If the human's head or torso enters the robot's primary workspace, it slows down or pauses.
4.  **No Pinch Points**: The cobot's physical design includes rounded joints and smooth surfaces to minimize the risk of injury in case of contact.

This synergy of perception and compliant control allows the robot and human to work together efficiently and safely, leveraging the robot's precision and endurance with the human's dexterity and problem-solving skills.

### Humanoid Robot Using Social Cues in a "Handover" Task

A common HRI task is a "handover," where a robot gives an object to a person. Effective execution of this task relies heavily on social cues to make it smooth and intuitive.

**Scenario**: A humanoid robot needs to hand a water bottle to a person.

**Using Social Cues**:

1.  **Approach and Gaze**: The robot approaches the person at a socially acceptable distance. It uses its vision system to make "eye contact" and orients its head towards the person to signal its intent to interact.
2.  **Gesture**: The robot extends its arm, holding the water bottle in a stable and predictable orientation. The gesture is clear and unambiguous.
3.  **Gaze Shift**: As the person reaches for the bottle, the robot shifts its gaze from the person's face to the water bottle, and then back to the person's face. This is a natural human cue that guides the person's attention and confirms the object of interaction.
4.  **Release Confirmation**: The robot uses tactile or force sensors in its gripper to detect when the person has taken a firm hold of the bottle. It does not release until it feels the appropriate force, preventing drops.
5.  **Retraction**: Once the handover is complete, the robot retracts its arm smoothly, signaling the end of the interaction.

**Why this is effective**:
By using these social cues (gaze, gesture, predictable movements), the robot makes its intentions clear and its behavior legible. This reduces the cognitive load on the human, making the interaction feel more natural, safe, and intuitive, rather than requiring the person to guess what the robot will do next.

## Exercises

1.  **Physical vs. Psychological Safety**:
    Provide an example of a robot behavior that is physically safe but psychologically unsafe for a human co-worker. How could this behavior be modified to improve psychological safety?
2.  **Compliant Control for Safety**:
    Explain how compliant control (both passive and active) contributes to safety in physical human-robot interaction. Why is a rigid, high-precision industrial robot often considered unsafe for direct collaboration with humans?
3.  **Role of Perception in Social HRI**:
    A humanoid robot is designed to act as a museum guide. Describe how perception (e.g., vision, audio) would be crucial for it to perform its duties effectively and in a socially acceptable manner.
4.  **Data Privacy Concerns**:
    A household assistant robot uses cameras and microphones to perform its tasks. What are some of the key data privacy concerns associated with such a robot? Suggest at least two measures that could be taken to mitigate these concerns.

## References

-   Siciliano, B., & Khatib, O. (Eds.). (2016). *Springer Handbook of Robotics*. Springer. (Includes comprehensive sections on HRI and robot safety).
-   Goodrich, M. A., & Schultz, A. C. (2007). *Human-Robot Interaction: A Survey*. Foundations and Trends® in Human–Computer Interaction. (Classic survey of the HRI field).
-   Fong, T., Nourbakhsh, I., & Dautenhahn, K. (2003). *A survey of socially interactive robots*. Robotics and Autonomous Systems, 42(3-4), 143-166. (Focuses on social HRI).
-   Haddadin, S., & De Luca, A. (2016). *Robot Collisions: A Survey on Detection, Isolation, and Identification*. IEEE Transactions on Robotics. (Technical survey on collision handling for safety).
-   ISO 10218-1:2011 & ISO 10218-2:2011. *Robots and robotic devices — Safety requirements for industrial robots*. (Key safety standards for industrial and collaborative robots).
