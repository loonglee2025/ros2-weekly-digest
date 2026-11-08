Title: ROS News for the Week of November 2nd, 2026 - Community News - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/ros-news-for-the-week-of-november-2nd-2026/59601

Final URL: https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601

Published Time: 2026-11-06T20:08:02+00:00

Markdown Content:
## post by Katherine_Scott 2 days ago

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-ros-news-for-the-week-of-november-2nd-2026-1)ROS News for the Week of November 2nd, 2026

![Image 1: :pizza:](https://emoji.discourse-cdn.com/noto/pizza.png?v=16)![Image 2: :italy:](https://emoji.discourse-cdn.com/noto/italy.png?v=16) Our first ever ROSCon in Italy was a smashing success this week as they way overshot their attendance goals for their first event! I just had a call with [@rbonghi](https://discourse.openrobotics.org/u/rbonghi) and he was brimming with pride and excitement after the event. Congratulations to the whole team and I look forward to hopefully joining you next year.

  

[![Image 3: 2670aca66a27a05cf1352388379aef28ca4af2d2_2_450x562](https://us1.discourse-cdn.com/flex022/uploads/ros/optimized/3X/1/a/1a9aa8c8198ad0d339258780f16bb810c92eaacb_2_200x250.jpeg)](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/1/a/1a9aa8c8198ad0d339258780f16bb810c92eaacb.jpeg "2670aca66a27a05cf1352388379aef28ca4af2d2_2_450x562")

![Image 4: :colombia:](https://emoji.discourse-cdn.com/noto/colombia.png?v=16)[Coming up tomorrow is our second annual ROS Meetup in Colombia.](https://discourse.openrobotics.org/t/ros-meetup-cartagena-colombia-7-nov-2026/57994) The team behind the event has put in a ton of work, and “meetup” might be under selling it, as it is a full day event for ROS developers in South America.

![Image 5: manyforge-preview](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/7/b/7b8af11bc750e6629cb173739f7ef81fa62ea5f8.gif)

  
[ManyForge](https://discourse.openrobotics.org/t/manyforge-a-new-manipulation-framework/59559) is an open-source, robot-brand-agnostic manipulation framework designed as a ROS-free C++ and Python core, using ROS exclusively as an integration layer for hardware drivers and controllers. The framework features a drag-and-drop graphical editor called the Composer, allowing users to build robot programs as behavior trees within a unified 3D environment that supports real-time collision checking, simulated previews, and live state monitoring

![Image 6: lopsy_demo](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/c/9/c9bcf62f3342d362f114477702cc6859542dbb99.webp)

  
 Cable-driven tentacle robots are really hot right now, but they do have actual uses out in the real world! I was really excited to see this [ROS 2-based workspace for a rod-driven, superelastic NiTi continuum robot](https://github.com/mmehdi98/lopsy_ws) featuring asymmetric rolling joints designed to steer chest catheters. The repository provides a highly efficient C++ static solver that maps rod tensions to joint angles, taking into account friction and bending stiffness to predict the robot’s shape in real time. Really cool stuff.  

[![Image 7: a3b80fd1bc8a39f40402b4eb00dd286788c8640d_2_1035x582](https://us1.discourse-cdn.com/flex022/uploads/ros/optimized/3X/6/c/6c0f134a8cfb0ce566dab0ef9c5dfbe9cae7d715_2_517x291.jpeg)](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/6/c/6c0f134a8cfb0ce566dab0ef9c5dfbe9cae7d715.jpeg "a3b80fd1bc8a39f40402b4eb00dd286788c8640d_2_1035x582")

[A couple of weeks ago during ROSCon, Intrinsic open sourced Intrinsic Core which includes their foundational capabilities and services from that have been used for real-world manufacturing deployments](https://discourse.openrobotics.org/t/intrinsic-core-released-open-source-ros-compatible-real-time-control-motion-planning-and-more/59457). There’s some really cool stuff in there like a reference solution for CNC machine tending, and a fairly performant kinematic solver that’s worth checking out. Intrinsic Core is interoperable with ROS via standard workspaces, message definitions, and tools, allowing developers to combine their existing ROS packages with Intrinsic capabilities.

  

[![Image 8: preview](https://us1.discourse-cdn.com/flex022/uploads/ros/optimized/3X/4/e/4e4d8b5a289f1fef76840373c6201183350a903b_2_345x203.jpeg)](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/4/e/4e4d8b5a289f1fef76840373c6201183350a903b.jpeg "preview")

Need a quick and easy way to visually edit a behavior tree? [Check out behaviortrees.com](https://discourse.openrobotics.org/t/browser-based-behaviortree-cpp-editor-with-nav2-import-export-free-open-source/59508)! It is a online graphical behavior tree editor that supports a variety of different formats.

  

[![Image 9: rviz_duck_ball](https://us1.discourse-cdn.com/flex022/uploads/ros/optimized/3X/e/a/ea14947b93e01fb241f63ad4b6ce19c878e687c2_2_345x229.png)](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/e/a/ea14947b93e01fb241f63ad4b6ce19c878e687c2.png "rviz_duck_ball")

The [microduck_ros2 project is a ros2 bridge to Pollen Robotics’ miniature “Microduck” biped](https://discourse.openrobotics.org/t/microduck-ros-2-integration-running-policies-in-mujoco-with-ros-2/59492). By wrapping the robot’s existing neural locomotion policies and physical actuator models, the package exposes standard ROS 2 interface like velocity commands, IMU data, and a head camera feed that enables developers to integrate ROS packages like Nav2.

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-events-2)Events

*   [2026-11-07 ROS Meetup Cartagena Colombia](https://discourse.openrobotics.org/t/ros-meetup-cartagena-colombia-7-nov-2026/57994)
*   [2026-11-09 Open Embedded Community Meeting #66](https://discourse.openrobotics.org/t/community-meeting-66-november-9-2026-3pm-utc/59560)
*   [2026-11-16 Cloud Robotics WG Meeting: Open Telemetry with Matthew Macdonald-Wallace](https://discourse.openrobotics.org/t/open-telemetry-the-next-steps-after-logs-with-matthew-macdonald-wallace-cloud-robotics-wg-meeting-2026-11-16/59358)
*   [2026-11-18 Gazebo Community Meeting: How OTTO by Rockwell Automation uses Gazebo](https://discourse.openrobotics.org/t/community-meeting-how-otto-by-rockwell-automation-uses-gazebo/59334)
*   [2026-11-25 ROS Japan Developer Kaigi](https://luma.com/scl8t92c)
*   [2026-12-07 Humanoid Robots for Space Exploration @ Humanoids 2026](https://space-robots.org/events/humanoids2026/)
*   [2026-12-07 => 2026-12-09 2026 IEEE-RAS 25th International Conference on Humanoid Robots](https://www.ieee-ras.org/event/2026-ieee-ras-25th-international-conference-on-humanoid-robots-humanoids-68892/)
*   [2026-12-12 => 2026-12-13 Maker Faire Shenzhen](https://www.shenzhenmakerfaire.com/)
*   [2027-01-30 => 2027-01-21 FOSDEM 2027 Robotics & Simulation Devroom](https://discourse.openrobotics.org/t/fosdem-2027-robotics-simulation-devroom-3rd-edition/59333)
*   [Bi-weekly ROS Asia Pacific Developer Meeting](https://github.com/fujitatomoya/ros-apac-developer-meeting)
*   [Robotics Meetup Bremen - every 1st Thursday of a month](https://discourse.openrobotics.org/t/robotics-meetup-bremen-every-1st-thursday-of-a-month/52832/8)

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-roscons-3)ROSCons

*   [2026-11-25 => 2026-11-26 ROSCon Belgium in Nivelles](https://roscon.ros.org/be/2026/) - registration open
*   [2026-12-03 => 2026-12-03 ROSCon India](https://rosconindia.in/)
*   [2026-12-03 => 2026-12-04 ROScon Turkey in Istanbul](https://roscon.ros.org/tr/2026/) - CFP opens soon
*   [2026-12-03 => 2026-12-04 ROS-Industrial Conference Europe 2026](https://rosindustrial.org/events/2026/12/3/ros-industrial-conference-europe-2026)
*   [2027-01-26 => 2027-01-28 ROSCon DE in Ulm](https://roscon.ros.org/de/2027/)
*   [2027-05-20 => 2027-05-21 ROSConJP in Osaka](https://roscon.ros.org/jp/2027/)

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-news-4)News

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-ros-5)ROS

## [](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-2nd-2026/59601#p-120059-police_car_light-got-a-minute-police_car_light-6)![Image 10: :police_car_light:](https://emoji.discourse-cdn.com/noto/police_car_light.png?v=16) Got a Minute? ![Image 11: :police_car_light:](https://emoji.discourse-cdn.com/noto/police_car_light.png?v=16)

_The ROS 2 image processing pipeline has not had a dedicated maintainer for as long as I’ve worked with the project._**We desperately need someone from the community to step up and become a maintainer for the package.** If you work heavily with computer vision and ROS this is a unique opportunity to become the go-to person for all things ROS and computer vision related.

[Long term contributor, and all around excellent human being, @peci1 is trying to resolve some outstanding issues in the package.](https://discourse.openrobotics.org/t/help-us-make-image-transport-and-point-cloud-transport-better-for-makoa/58979) This is a unique opportunity to get mentored by one of our long term ROS contributors and make a major contribution to the project. If I wasn’t already buried under an overwhelming amount of work I certainly would be volunteering for the job! If you are an early career engineer who would like to make an impact on the project this is a unique opportunity to contribute as your efforts will make a positive impact on almost every robot that uses ROS 2.

read  5 min

## Pinned globally 2 days ago

## post by Vanessa_Yamzon_Orsi 23 hours ago
