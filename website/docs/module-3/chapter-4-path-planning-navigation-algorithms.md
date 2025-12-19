---
id: 34
title: Path Planning and Navigation Algorithms
slug: /module-3/chapter-4-path-planning-navigation-algorithms
---

# Path Planning and Navigation Algorithms

## Objective and Learning Outcomes

### Objective
To introduce various algorithms used for robot path planning and autonomous navigation.

### Learning Outcomes
By the end of this chapter, you should be able to:
- [ ] Differentiate between global and local path planning.
- [ ] Understand the principles of common path planning algorithms (e.g., A*, RRT).
- [ ] Explain basic obstacle avoidance strategies.

## Key Topics

### Global vs. Local Path Planning

Robot navigation involves getting a robot from a starting point to a destination. This broad task is typically broken down into two major components: **global path planning** and **local path planning**. They operate at different levels of abstraction and time horizons.

#### Global Path Planning
-   **Definition**: Global path planning, also known as mission planning or offline planning, aims to find an optimal path from a start location to a goal location using a complete map of the environment. This map is typically known in advance or built during an initial exploration phase.
-   **Characteristics**:
    -   **Offline**: Usually computed before the robot begins its movement or when there are significant changes to the environment.
    -   **Optimal**: Algorithms often strive for an optimal path (e.g., shortest distance, least energy, safest route) given the known map.
    -   **Complete Map Required**: Relies on a full representation of the environment, including obstacles.
-   **Algorithms**: A* search, Dijkstra's algorithm, Probabilistic Roadmaps (PRM), Rapidly-exploring Random Trees (RRT).
-   **Humanoid Relevance**: Used to determine the overall route through a building or a complex outdoor area before a humanoid robot starts moving.

#### Local Path Planning
-   **Definition**: Local path planning, also known as reactive planning or online planning, operates in real-time within a smaller, dynamic, and often partially unknown local environment. Its primary role is to avoid immediate obstacles not present in the global map or to react to unexpected dynamic changes.
-   **Characteristics**:
    -   **Online/Real-time**: Continuously re-plans based on real-time sensor data.
    -   **Reactive**: Focuses on immediate obstacle avoidance and adjusting to dynamic changes.
    -   **Partial Map**: Uses sensory information from the robot's local perception horizon (e.g., Lidar scans, camera feeds).
    -   **Sub-optimal**: Typically generates safe, feasible paths rather than globally optimal ones.
-   **Algorithms**: Dynamic Window Approach (DWA), Artificial Potential Fields (APF), Vector Field Histogram (VFH).
-   **Humanoid Relevance**: Crucial for a humanoid robot walking through a crowded room, avoiding people who suddenly move into its path, or navigating around an object that was not on the original map.

#### Interplay
Global and local planners typically work in tandem. The global planner provides a high-level, long-term trajectory, while the local planner makes real-time adjustments to navigate immediate surroundings and avoid collisions, ensuring the robot stays as close as possible to the global path.

### Common Path Planning Algorithms

The core of navigation lies in finding a path. Numerous algorithms have been developed to tackle the path planning problem, each with its strengths and typical use cases.

#### 1. Graph Search Algorithms (e.g., Dijkstra's, A*)
-   **Principle**: These algorithms model the robot's environment as a graph (nodes and edges), where nodes represent locations and edges represent traversable paths. They search this graph to find the shortest or lowest-cost path from start to goal.
-   **Dijkstra's Algorithm**: Finds the shortest paths from a single source node to all other nodes in a graph, considering edge weights.
-   **A* Search Algorithm**: An extension of Dijkstra's that uses a heuristic function to guide its search towards the goal, making it significantly more efficient for many problems. It estimates the cost from the current node to the goal, prioritizing paths that seem more promising.
-   **Applications**: Suitable for environments that can be discretized into a grid or graph, finding optimal paths in known, static environments (often used in global planning).

#### 2. Sampling-Based Algorithms (e.g., PRM, RRT)
-   **Principle**: Instead of exhaustively searching a graph, these algorithms randomly sample points in the robot's configuration space (all possible positions and orientations) to build a roadmap or tree. They are particularly effective for high-dimensional spaces (robots with many degrees of freedom) and complex environments.
-   **Probabilistic RoadMap (PRM)**: Builds a graph by connecting randomly sampled collision-free configurations (nodes) with simple paths (edges). Once the roadmap is built, a standard graph search (like A*) can be used to find a path.
-   **Rapidly-exploring Random Tree (RRT)**: Builds a tree rooted at the start configuration. It incrementally extends the tree by sampling a random configuration and extending the nearest tree node towards it. This process quickly explores the configuration space.
-   **Applications**: Ideal for complex, high-dimensional configuration spaces where traditional grid-based searches are computationally prohibitive (e.g., robot arms navigating cluttered spaces, complex mobile robot platforms). Often used in global planning).

#### 3. Potential Field Methods
-   **Principle**: Treats the robot as a point influenced by "forces" in the environment. The goal exerts an attractive force, while obstacles exert repulsive forces. The robot then moves in the direction of the resultant force.
-   **Applications**: Simple and effective for local obstacle avoidance in dynamic environments. However, can get stuck in local minima (where repulsive and attractive forces cancel out, preventing the robot from reaching the goal).

The choice of algorithm depends on factors like the dimensionality of the robot's space, the nature of the environment (static/dynamic, known/unknown), and the requirement for optimality versus computational speed.

### Obstacle Avoidance Strategies

Obstacle avoidance is a critical component of local path planning, ensuring the robot can navigate safely in dynamic and uncertain environments. It involves detecting obstacles and generating collision-free trajectories in real-time.

#### 1. Reactive Obstacle Avoidance
-   **Principle**: These methods respond directly to sensor readings without explicit knowledge of the environment geometry beyond the immediate vicinity. They are fast but can be myopic.
-   **Example: Potential Field Method**: As introduced earlier, obstacles generate repulsive forces that push the robot away, while the goal generates an attractive force. The robot then moves along the resultant vector.
-   **Example: Vector Field Histogram (VFH)**: Uses a histogram grid to represent obstacle density around the robot. It then selects the best direction to move through "valleys" in the histogram (clear paths).

#### 2. Model Predictive Control (MPC)
-   **Principle**: MPC uses a dynamic model of the robot and its environment to predict future states. It then optimizes a control sequence over a short time horizon to achieve goals (e.g., reaching a target, avoiding obstacles) while respecting constraints. It re-plans at each step.
-   **Humanoid Relevance**: Highly effective for dynamic, agile robots that need to react quickly to changing conditions. Used in advanced locomotion and navigation systems for humanoids.

#### 3. Dynamic Window Approach (DWA)
-   **Principle**: This method samples a set of possible velocities for the robot and simulates the robot's trajectory for each velocity over a short time horizon. It then evaluates these trajectories based on criteria like obstacle proximity, progress toward the goal, and velocity. The best velocity is chosen.
-   **Applications**: Commonly used for wheeled mobile robots to achieve smooth, collision-free local navigation.

#### 4. Behavior-Based Control
-   **Principle**: Decomposes robot control into a set of independent behaviors (e.g., "avoid obstacles," "go to goal," "follow wall"). These behaviors run concurrently and often compete or cooperate to produce the robot's overall motion.
-   **Humanoid Relevance**: Can be used to create robust and reactive navigation systems by combining simple, well-defined behaviors.

Effective obstacle avoidance often combines elements from these strategies, using sensor data (Lidar, cameras) to build a local understanding of the environment and then applying algorithms to generate safe and efficient movements.

## Examples

### Simple A* Search on a Grid Map (Conceptual)

The A* search algorithm is widely used in path planning for finding the shortest path between a start node and a goal node in a graph or grid. It combines features of Dijkstra's algorithm (guarantees optimality) with a heuristic approach (guides the search, improving efficiency).

**Conceptual Setup**:
Imagine a 2D grid map where:
-   **Nodes**: Each cell in the grid is a node.
-   **Edges**: Movement between adjacent (up, down, left, right, or diagonally) cells represents an edge.
-   **Obstacles**: Some cells are blocked (obstacles) and cannot be traversed.
-   **Start Node (S)**: The robot's initial position.
-   **Goal Node (G)**: The desired destination.

**A* Principle**:
A* evaluates each potential path by combining two cost functions for each node `n`:
-   `g(n)`: The actual cost from the start node `S` to node `n`.
-   `h(n)`: The estimated cost (heuristic) from node `n` to the goal node `G`. (e.g., Euclidean distance or Manhattan distance).
The algorithm aims to minimize `f(n) = g(n) + h(n)`.

**Steps (Conceptual)**:
1.  **Initialization**: Start at node `S`. Add `S` to an "open list" (nodes to be evaluated).
2.  **Iteration**:
    a.  Select the node `n` from the "open list" with the lowest `f(n)` value.
    b.  Move `n` from the "open list" to a "closed list" (nodes already evaluated).
    c.  If `n` is the goal node `G`, reconstruct the path by tracing back from `G` to `S`.
    d.  For each neighbor `m` of `n`:
        i.   If `m` is an obstacle or is in the "closed list", ignore it.
        ii.  Calculate `g(m)` and `f(m)`.
        iii. If `m` is not in the "open list" or if a new path to `m` is better (lower `g(m)`), update `m`'s costs and set `n` as its parent. Add `m` to the "open list".
3.  **Termination**: The algorithm terminates when the goal `G` is reached or when the "open list" is empty (meaning no path exists).

**Visual Analogy**:
Imagine A* as a smart explorer. It tries to find the shortest path from its current location to a destination. It always prioritizes exploring paths that seem both "short so far" (low `g(n)`) and "close to the destination" (low `h(n)`) making it efficient. It meticulously marks visited locations and re-evaluates routes to ensure it finds the optimal path.

### Conceptual Description of RRT (Rapidly-exploring Random Tree) Expansion

The Rapidly-exploring Random Tree (RRT) algorithm is a powerful sampling-based path planning technique particularly well-suited for high-dimensional spaces and complex environments with many obstacles. Unlike A* which explores a grid, RRT "grows" a tree to explore the free configuration space.

**Core Idea**: The RRT algorithm works by biased random exploration. It aims to quickly find a path by growing a tree from the start configuration outwards, favoring expansion into unexplored regions of the configuration space.

**Steps (Conceptual)**:
1.  **Initialization**: Start with a tree `T` consisting only of the initial robot configuration `q_start`.
2.  **Iterative Expansion**: Repeat `N` times (or until goal is reached):
    a.  **Sample Random Configuration (`q_rand`)**: Randomly pick a point `q_rand` anywhere in the robot's configuration space.
    b.  **Find Nearest Node (`q_nearest`)**: In the current tree `T`, find the node `q_nearest` that is closest to `q_rand`.
    c.  **Steer Towards `q_rand` (`q_new`)**: Extend a step from `q_nearest` towards `q_rand`. This step should be of a fixed small length. The new configuration `q_new` is the endpoint of this step.
    d.  **Collision Check**: If the path segment from `q_nearest` to `q_new` is collision-free (i.e., `q_new` is not inside an obstacle), add `q_new` as a new node to the tree `T`, and `q_nearest` as its parent.
3.  **Path Found**: If `q_new` is within a certain distance of the `q_goal` (target configuration), a path is considered found. A final path can then be generated by connecting `q_new` to `q_goal` and tracing back from `q_new` to `q_start` through the tree.

**Visual Analogy**:
Imagine a robot in a dense forest trying to find a clearing. Instead of systematically clearing paths (like A*), RRT throws random "seeds" into the forest. From its current position, it picks the nearest seed and tries to take a step towards it. This process quickly spreads the robot's exploration across the forest, making it efficient at finding a path even if the forest is very complicated and dense. It prioritizes exploration of new, unvisited areas.

### Basic Potential Field Method (Conceptual)

The Artificial Potential Field (APF) method is a reactive obstacle avoidance strategy that models the robot's environment as a field of forces. The robot is treated as a particle, and it navigates by being "pushed" and "pulled" by these forces.

**Core Idea**:
-   **Attractive Force**: The goal location exerts an attractive force on the robot, pulling it towards the target.
-   **Repulsive Force**: Obstacles in the environment exert repulsive forces on the robot, pushing it away from them. The closer the obstacle, the stronger the repulsive force.

**How it Works (Conceptual)**:
1.  **Calculate Forces**: At each time step, the robot calculates the attractive force from the goal and the repulsive forces from all nearby obstacles based on its sensor readings.
2.  **Sum Forces**: These forces are summed vectorially to get a resultant force vector.
3.  **Move Robot**: The robot moves in the direction of this resultant force vector (or its velocity is adjusted according to it).

**Advantages**:
-   **Simplicity**: Conceptually straightforward and easy to implement.
-   **Real-time**: Highly reactive, suitable for dynamic obstacle avoidance.

**Disadvantages**:
-   **Local Minima**: The robot can get trapped in local minima where attractive and repulsive forces cancel each other out, preventing it from reaching the goal even if a clear path exists. This often happens in U-shaped obstacles.
-   **Oscillations**: Can cause oscillatory behavior when navigating narrow passages or between closely spaced obstacles.

**Visual Analogy**:
Imagine dropping a metal ball onto a bumpy landscape. The goal is a powerful magnet, pulling the ball towards it. Obstacles are like hills or magnets with opposite poles, pushing the ball away. The ball (robot) simply follows the path of least resistance determined by these forces.

## Exercises



1.  **Global vs. Local Planning Scenario**:

    A delivery robot needs to transport a package from one building to another across a university campus. The campus map is mostly static (buildings, roads) but contains dynamic elements (pedestrians, bicycles). Describe how global and local path planning would work together in this scenario, highlighting the role of each.

2.  **A* vs. RRT**:

    Compare and contrast the A* search algorithm and the RRT algorithm. For what types of path planning problems (e.g., simple grid, high-dimensional manipulator arm in cluttered space) would each be preferred, and why?

3.  **Potential Field Limitations**:

    Explain the "local minima" problem in Artificial Potential Field methods for obstacle avoidance. Describe a scenario where a robot using only this method might fail to reach its goal, even if a path exists.

4.  **Obstacle Avoidance Strategy for a Humanoid**:

    A humanoid robot is navigating a crowded exhibition hall. Discuss which obstacle avoidance strategies (reactive, MPC, DWA, behavior-based) would be most suitable for its local navigation, considering both safety and fluidity of movement. Justify your choices.



## References

-   Siegwart, R., Nourbakhsh, I. R., & Scaramuzza, D. (2011). *Introduction to Autonomous Mobile Robots* (2nd ed.). MIT Press. (Foundational text, covers path planning and navigation).
-   LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press. (Comprehensive resource on motion planning algorithms, available online).
-   Thrun, S., Burgard, W., & Fox, D. (2005). *Probabilistic Robotics*. MIT Press. (Covers probabilistic approaches to planning and navigation).
-   Choset, H., et al. (2005). *Principles of Robot Motion: Theory, Algorithms, and Implementations*. MIT Press. (In-depth look at motion planning fundamentals).
-   Faul, E. M., & Jones, A. H. (2020). *Recent Advances in Robot Path Planning: A Survey*. Robotics and Autonomous Systems. (Review paper summarizing recent developments in the field).


