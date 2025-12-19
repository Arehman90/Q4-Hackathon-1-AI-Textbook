---
id: 32
title: Types of Gaits
slug: /module-3/chapter-2-types-of-gaits
---

# Types of Gaits

## Objective and Learning Outcomes

### Objective
To explain various gaits used by legged robots and their applications.

### Learning Outcomes
By the end of this chapter, you should be able to:
- [ ] Differentiate between static and dynamic gaits.
- [ ] Understand common gaits for different numbers of legs (e.g., tripod, crawl, trot).
- [ ] Explain factors influencing gait selection.

## Key Topics

### Static vs. Dynamic Gaits

Gaits are the coordinated patterns of leg movements that a legged robot uses to move. Understanding the distinction between static and dynamic gaits is fundamental to designing stable and efficient locomotion strategies.

#### Static Gaits
-   **Definition**: A gait is considered static if the robot's center of gravity (CoG) always remains within the support polygon formed by the ground contact points of its feet. This means the robot is always stable, even if it were to freeze its movement at any point.
-   **Characteristics**:
    -   Slow speed, as at least three legs (for a quadruped or hexapod) or a larger base of support must always be on the ground.
    -   High stability, inherent resistance to tipping.
    -   Lower energy efficiency for continuous motion compared to dynamic gaits, as it often involves lifting and placing legs carefully.
-   **Applications**: Ideal for robots operating in highly uneven or unpredictable terrains where continuous stability is paramount, or for tasks requiring precision and a high degree of static equilibrium (e.g., inspection, manipulation on rough ground).

#### Dynamic Gaits
-   **Definition**: A gait is considered dynamic if the robot's center of gravity is allowed to move outside the support polygon. Stability is maintained through continuous motion, momentum, and active control. If the robot were to freeze mid-step, it would likely fall.
-   **Characteristics**:
    -   Higher speeds and agility compared to static gaits.
    -   More energy-efficient for rapid and continuous motion.
    -   Requires sophisticated active balance control systems to manage momentum and prevent falls.
    -   Often involves periods where only one or two legs are in contact with the ground (e.g., running, jumping).
-   **Applications**: Essential for robots operating at high speeds, traversing large distances efficiently, or performing highly agile maneuvers (e.g., Boston Dynamics' Atlas running and jumping).

The choice between static and dynamic gaits depends critically on the robot's design, its environment, and the tasks it needs to perform. Humanoid robots primarily employ dynamic gaits for walking, running, and climbing to mimic human-like agility and efficiency.

### Common Gaits for Legged Robots

Legged robots can employ a variety of gaits, each suited for different speeds, terrains, and stability requirements. The complexity of gait generation increases with the number of legs and the desire for dynamic movements.

#### For Quadrupedal Robots (4 Legs)
-   **Walk (Crawl) Gait**: A very stable static gait where only one leg is lifted at a time, keeping three legs on the ground to form a stable support triangle. This is slow but highly stable, suitable for very rough terrain.
-   **Trot Gait**: A dynamic gait where diagonal pairs of legs move in unison (e.g., front-left and rear-right move together, then front-right and rear-left). This is faster and more energy-efficient than a walk, but requires active balance control.
-   **Pace Gait**: Similar to a trot, but lateral pairs of legs move in unison (e.g., front-left and rear-left move together, then front-right and rear-right). Less common in robots as it can be laterally unstable.
-   **Gallop Gait**: A high-speed, dynamic gait where all four legs may be off the ground for brief periods. Requires significant dynamic stability control.

#### For Hexapodal Robots (6 Legs)
-   **Tripod Gait**: A common and highly stable static gait. Three legs move simultaneously while the other three provide a stable tripod support. For example, legs 1, 3, 5 move, then legs 2, 4, 6 move. This ensures continuous static stability.
-   **Wave Gait**: A slow, highly stable static gait where legs move sequentially, one after another, creating a wave-like motion along the robot's body. Always maintains maximum number of legs on the ground.

#### For Bipedal Robots (2 Legs)
-   **Walk Gait**: A dynamic gait where the robot continuously shifts its weight from one leg to the other. There is typically a period of double support (both feet on the ground) and single support (one foot on the ground) during each step. Requires advanced balance control.
-   **Run Gait**: A dynamic gait that involves a flight phase where both feet are off the ground simultaneously. Much faster but requires even more sophisticated dynamic balance control.

The selection of a gait is a trade-off between speed, stability, energy efficiency, and terrain adaptability, and is often governed by the control system's ability to manage the robot's dynamics.

### Factors Influencing Gait Selection

The optimal gait for a legged robot is not universal; it depends on a multitude of factors related to the robot's design, its intended environment, and the task at hand. Understanding these influencing factors is crucial for effective robot design and control.

1.  **Number of Legs**:
    -   Robots with more legs (e.g., hexapods) inherently offer greater static stability and redundancy, allowing for simpler static gaits.
    -   Robots with fewer legs (e.g., bipedal) require more complex dynamic gaits and sophisticated balance control.

2.  **Terrain Characteristics**:
    -   **Flat, smooth surfaces**: Wheels are most efficient. If legged, dynamic gaits (e.g., trotting, running) can be used for speed.
    -   **Uneven, cluttered terrain**: Static gaits are often preferred for stability and careful foot placement. Legged robots excel here.
    -   **Stairs/Obstacles**: Specific gaits are needed to carefully ascend/descend or step over obstacles, often involving higher leg lifts and slower movements.

3.  **Speed Requirements**:
    -   **Low speed/precision**: Static gaits provide maximum stability for precise manipulation or inspection.
    -   **High speed**: Dynamic gaits are necessary to achieve faster locomotion, often involving aerial phases.

4.  **Energy Efficiency**:
    -   Certain gaits are more energy-efficient than others for a given speed and terrain. Dynamic gaits can be more efficient at higher speeds by leveraging momentum.
    -   Robots with limited power sources (e.g., battery-powered) must prioritize energy-efficient gaits.

5.  **Payload and Robot Mass**:
    -   Heavier robots or those carrying significant payloads require gaits that can handle the increased weight and inertia, often demanding more robust actuators and stable support phases.

6.  **Control Complexity**:
    -   Static gaits are generally simpler to control as they don't require active balance.
    -   Dynamic gaits demand sophisticated real-time control algorithms to manage the robot's changing center of mass and maintain stability, often involving sensor feedback (IMUs, force sensors).

7.  **Interaction with Environment/Humans**:
    -   For safe human-robot interaction or delicate tasks, compliant gaits that can absorb impacts or adapt to unexpected forces are desirable.

By considering these factors, engineers can select or design gaits that optimize a robot's performance for its specific mission.

## Examples

### Textual Description of Tripod Gait for a Hexapod

The tripod gait is a classic example of a static gait commonly used by hexapod (six-legged) robots. It offers excellent stability and is relatively simple to implement.

**Mechanism**:
The six legs of the robot are divided into two alternating sets of three. When one set of three legs lifts off the ground and moves forward, the other set of three legs remains firmly on the ground, forming a stable tripod support.

**Steps**:
1.  **Set 1 (Support)**: Legs 1 (front-left), 3 (middle-right), and 5 (rear-left) are on the ground, supporting the robot.
2.  **Set 2 (Swing)**: Legs 2 (front-right), 4 (middle-left), and 6 (rear-right) lift off the ground and swing forward.
3.  **Placement**: Set 2 legs are placed on the ground, forming a new support tripod.
4.  **Set 1 (Swing)**: The robot shifts its weight onto Set 2 legs, and then Set 1 legs lift off and swing forward.
5.  **Repeat**: This alternating pattern continues, allowing the robot to move forward while always maintaining static stability.

**Why it's effective**:
-   **Static Stability**: At any point in time, at least three legs form a wide support polygon, ensuring the robot remains stable even on uneven terrain without needing active balance control.
-   **Simplicity**: The coordinated movement of only two groups of legs simplifies the control algorithms compared to more complex dynamic gaits.
-   **Obstacle Traversal**: Each swinging leg can be independently positioned to step over obstacles, making it versatile for rough environments.

This gait is a fundamental strategy for achieving stable and robust locomotion in multi-legged robots.

### Example of a Dynamic Gait for a Quadruped: The Trot

The trot is a common dynamic gait for quadrupedal robots (four legs) that allows for faster and more energy-efficient movement than static gaits. It is characterized by the simultaneous movement of diagonally opposite pairs of legs.

**Mechanism**:
The robot moves its legs in pairs that are diagonally opposite. For example, the front-left and rear-right legs move together, while the front-right and rear-left legs move together.

**Steps**:
1.  **Phase 1 - Diagonal Pair 1 in Swing**: The front-left and rear-right legs lift off the ground and swing forward. During this time, the robot is supported by the front-right and rear-left legs.
2.  **Phase 1 - Diagonal Pair 1 in Support**: The front-left and rear-right legs are placed on the ground.
3.  **Phase 2 - Diagonal Pair 2 in Swing**: The front-right and rear-left legs lift off the ground and swing forward. The robot is now supported by the front-left and rear-right legs.
4.  **Phase 2 - Diagonal Pair 2 in Support**: The front-right and rear-left legs are placed on the ground.
5.  **Repeat**: This alternating pattern continues, creating a rhythmic, springy motion.

**Why it's dynamic**:
During a trot, there are moments (or phases) when the robot's center of gravity may fall outside the support polygon formed by the two supporting legs. Stability is not maintained statically, but dynamically through continuous motion and active control. The robot uses its momentum and rapid shifts in weight to prevent falling.

**Humanoid Relevance**:
While trot is specific to quadrupeds, the underlying principles of dynamic stability control, momentum management, and active balance are highly relevant to bipedal (humanoid) walking and running. Humanoid robots, like Boston Dynamics' Atlas, use similar advanced control strategies to achieve their incredibly agile dynamic gaits.

## Exercises

1.  **Static vs. Dynamic Gaits**:
    A robot is designed to inspect a fragile historical site with extremely uneven terrain. Would you recommend a static or dynamic gait for this robot? Justify your choice by explaining the advantages and disadvantages of each gait type in this specific scenario.
2.  **Gait Selection for a Delivery Quadruped**:
    Consider a quadrupedal robot tasked with delivering packages across a suburban environment (pavements, grass, occasional stairs). Describe which gaits (walk, trot, gallop) might be most suitable for different parts of its mission and why.
3.  **Humanoid Running**:
    Humanoid robots often employ dynamic gaits for running. Explain what "dynamic stability" means in this context and why it's crucial for achieving high-speed bipedal locomotion. What are the main challenges in controlling such a gait?
4.  **Factors Affecting Gait**:
    A hexapod robot's mission changes from indoor warehouse inspection (flat, smooth surface) to outdoor agricultural monitoring (rough, muddy fields). Discuss how at least three factors influencing gait selection would lead to a change in the robot's preferred gait.

## References

-   Raibert, M. H. (1986). *Legged Robots That Balance*. MIT Press. (Foundational work on dynamic legged locomotion).
-   Waldron, K. J., & Schmiedeler, J. P. (2015). *Kinetics, Dynamics, and Design of Robotic Systems*. CRC Press. (Comprehensive chapters on legged robot gaits and design).
-   Siciliano, B., & Khatib, O. (Eds.). (2016). *Springer Handbook of Robotics*. Springer. (Detailed sections on legged robot locomotion and control).
-   Kim, D., et al. (2019). *Highly Dynamic Locomotion for a Quadruped Robot using Whole-Body Control*. Science Robotics. (Recent paper showcasing dynamic quadrupedal gaits).
-   Agarwal, R., & Kumar, V. (2021). *Gait Generation and Control for Legged Robots*. IEEE Robotics & Automation Magazine. (Review of modern gait generation techniques).
