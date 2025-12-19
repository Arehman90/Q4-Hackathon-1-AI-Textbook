import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Module 1: Physical AI Fundamentals',
      items: [
        'chapter-1/core-concepts',
        'chapter-1/simulations',
        'chapter-1/real-world',
        'chapter-1/exercises',
        'chapter-1/references',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Robotics Hardware & Kinematics',
      items: [
        'module-2/21', // module-2/chapter-1-kinematics.md
        'module-2/22', // module-2/chapter-2-sensors.md
        'module-2/23', // module-2/chapter-3-actuators',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: Robot Locomotion & Navigation',
      items: [
        'module-3/31', // chapter-1-introduction-locomotion.md
        'module-3/32', // chapter-2-types-of-gaits.md
        'module-3/33', // chapter-3-legged-wheeled-robots.md
        'module-3/34', // chapter-4-path-planning-navigation-algorithms.md
        'module-3/35', // chapter-5-sensor-integration-navigation.md
      ],
    },
  ],
};

export default sidebars;
