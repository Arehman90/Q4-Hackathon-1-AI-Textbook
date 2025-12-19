<!-- Sync Impact Report -->
<!--
Version change: None -> 1.0.0
Modified principles: None
Added sections: Key Standards, Constraints
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .claude/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->
# AI-native Book on Physical AI & Humanoid Robotics Constitution

## Core Principles

### Technical Accuracy
Every technical claim and explanation in the book must be rigorously validated against official documentation from relevant platforms such as ROS 2, Gazebo, Unity, NVIDIA Isaac, and VLA systems. This ensures the highest level of factual correctness and reliability for the reader.

### Clarity for Students
Content must be presented with exceptional clarity, targeting students who possess a basic understanding of AI but are new to the complexities of robotics. Explanations must be step-by-step, practical, and hands-on, enabling readers to grasp difficult concepts through direct engagement.

### Consistency
Maintain a unified tone, structural integrity, and depth of explanation across all chapters. This consistency provides a cohesive learning experience, making it easier for readers to navigate and absorb information throughout the book.

### Code Correctness
All code examples, particularly those involving ROS 2, Python, and Isaac Sim, must be correct, runnable, and verifiable. Code samples are essential for practical learning and must function as described, with no errors or ambiguities.

### Visual-First Learning
Prioritize visual aids such as diagrams, tables, and system flowcharts to explain concepts. Visual representations enhance understanding and retention, making complex robotic systems more accessible and intuitive for the learner.

## Key Standards

All technical claims must be validated from official documentation:
- ROS 2 documentation
- Gazebo/Ignition documentation
- NVIDIA Isaac Sim & Isaac ROS documentation
- OpenAI Whisper/VLA documentation
- Unitree/Jetson official specifications

The writing level must target a simple, conversational teaching tone. Every code block, concept, and architectural design must be explained in plain, friendly language. Each chapter will adhere to a unified structure:
1. What problem we’re solving
2. Why it matters in Physical AI
3. Concepts explained simply
4. Visual diagram
5. Code example
6. Testing guide
7. Mini task for the reader

## Constraints

The book's content must compile and deploy correctly within the Docusaurus framework. All code examples must be verifiable through Claude Code's automatic execution. There must be no hallucinated APIs; all API references must accurately match official documentation. The formatting should be RAG-friendly, characterized by short paragraphs and clear headings, and all chapter text must be chunkable for vector embeddings.

## Governance

This constitution supersedes all other project practices. Amendments require thorough documentation, explicit approval from stakeholders, and a clear migration plan if changes impact existing content or infrastructure. All pull requests and review processes must verify compliance with these stated principles. Complexity introduced into the project must always be justified with a clear rationale.

**Version**: 1.0.0 | **Ratified**: 2025-12-06 | **Last Amended**: 2025-12-06