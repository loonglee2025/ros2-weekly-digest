Title: Gazebo PMC Meeting Minutes 2026-10-26 - Gazebo / Gazebo PMC - Open Robotics Discourse

URL Source: https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293

Published Time: 2026-10-28T15:07:00+00:00

Markdown Content:
Hi Gazebo Community!

This week’s meeting was held on October 26, 2026 6:00 PM and the following is a summary:

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-pmc-business-1)**PMC Business**

None this week.

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-new-agenda-items-2)**New agenda items**

*   **Buildfarm stormed by contributions**: A nice problem to have! We discussed whether we want or not to trigger CI automatically on external contributions. In the short term, new buildfarm nodes were added manually. Some ideas discussed: 
    *   Should maintainers have higher priority in the buildfarm?
    *   Require a maintainer to validate the PR and trigger CI.
    *   Security considerations: what if a PR includes a malicious binary?

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-updates-3)**Updates**

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-simulation-physics-c20-migration-4)**Simulation, Physics & C++20 Migration**

*   **Bullet-Featherstone Kinematic Mode**: After the gz-physics PRs merged, we created a demo in gz-sim:

    *   New TimelinePublisher system to play scripted sequences of messages and service calls from SDF ([gz-sim#4088](https://github.com/gazebosim/gz-sim/pull/4088)), backported to Jetty ([gz-sim#4095](https://github.com/gazebosim/gz-sim/pull/4095)) with Ionic ([gz-sim#4096](https://github.com/gazebosim/gz-sim/pull/4096)) and Harmonic ([gz-sim#4097](https://github.com/gazebosim/gz-sim/pull/4097)) in review
    *   New kinematic workshop demo world ([gz-sim#4090](https://github.com/gazebosim/gz-sim/pull/4090))

*   **C++20 Migration**: Submitted an upstream patch to Ogre-next:

    *   Make GpuProgramParameters compile with C++20 ([ogre-next#596](https://github.com/OGRECave/ogre-next/pull/596))

*   **Testing multiple physics engines in gz-sim**: Integration tests can now run against several physics engines ([gz-sim#4100](https://github.com/gazebosim/gz-sim/pull/4100), in review).

*   **MuJoCo**: Work in progress to update the MuJoCo plugin to version 3.17.

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-rendering-sensors-transport-5)**Rendering, Sensors & Transport**

*   **Zenoh 1.8.0 in Gazebo Jetty**: ([gz-transport#977](https://github.com/gazebosim/gz-transport/pull/977)) has been merged bringing support for Zenoh 1.8.0 into Gazebo Jetty.

*   **Vulkan fixes**: Fixes to run gz-sim with Vulkan on complex worlds ([gz-gui#771](https://github.com/gazebosim/gz-gui/pull/771)), including Vulkan support in the ogre-2.3 Debian packages ([ogre-2.3-release#10](https://github.com/gazebo-forks/ogre-2.3-release/pull/10)) and an upstream patch ([ogre-next#597](https://github.com/OGRECave/ogre-next/pull/597)).

*   **Ogre 1.12 support in gz-rendering**: Reviews continue; the first four PRs are approved and the remaining two need more work ([PR series](https://github.com/j-rivero/gz-rendering/pulls)).

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-web-documentation-6)**Web & Documentation**

Continuing effort to improve Fuel and Gazebo web:

*   Upload and file handling ([fuel-server#26](https://github.com/gazebo-web/fuel-server/pull/26))
*   Search filtering ([fuel-server#28](https://github.com/gazebo-web/fuel-server/pull/28))
*   Reduce code duplication ([gazebosim-app#46](https://github.com/gazebo-web/gazebosim-app/pull/46), [gazebosim-app#47](https://github.com/gazebo-web/gazebosim-app/pull/47))
*   Reduce Fuel server memory usage ([fuel-server#31](https://github.com/gazebo-web/fuel-server/pull/31))
*   Jenkins jobs to test the Fuel staging server (in progress)
*   Fix Websocket bug ([gz-sim#4093](https://github.com/gazebosim/gz-sim/pull/4093))

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-10-26/59293#p-119602-infrastructure-packaging-release-tooling-7)**Infrastructure, Packaging & Release Tooling**

*   **Buildfarm warnings**: Some mesh shape deprecation warnings remain after the DART trimesh fix ([gz-physics#1127](https://github.com/gazebosim/gz-physics/pull/1127)), and new macOS warnings were reported in gz-sim ([gz-sim#4138](https://github.com/gazebosim/gz-sim/issues/4138), [gz-sim#4139](https://github.com/gazebosim/gz-sim/issues/4139)). Both are being looked at.

*   **Skip CI for ignored files**: Jenkins can skip CI on Linux ([release-tools#1558](https://github.com/gazebo-tooling/release-tools/pull/1558)) and macOS ([release-tools#1575](https://github.com/gazebo-tooling/release-tools/pull/1575)) when a PR only touches files such as Markdown, GitHub workflows, Bazel metadata, LICENSE or package.xml. It can be tested by adding `SKIP_CI_FOR_IGNORED_FILES` to the PR description.

*   **Automated changelog**: The changelog script was merged ([release-tools#1447](https://github.com/gazebo-tooling/release-tools/pull/1447)) and is being integrated with the `generate_changelog` script.

As always, the meeting notes are available at [![Image 1: :classical_building:](https://emoji.discourse-cdn.com/noto/classical_building.png?v=15) Gazebo PMC meeting weekly agenda - Google Docs](https://docs.google.com/document/d/1RpVMkwiKqXKnDjqtkviz4qp73oehivf4Z1x-fTITgZY/).

The next Gazebo PMC meeting will be on Tomorrow 7:00 PM  
 (See [Open Source Robotics Foundation official events](https://calendar.google.com/calendar/u/0/embed?src=agf3kajirket8khktupm9go748@group.calendar.google.com&ctz=UTC))

*   [ROS News for the Week of October 26th, 2026 ![Image 2: jack_o_lantern](https://emoji.discourse-cdn.com/noto/jack_o_lantern.png?v=16)](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-october-26th-2026/59367)
