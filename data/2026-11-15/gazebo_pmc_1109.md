Title: Gazebo PMC Meeting Minutes 2026-11-09 - Gazebo / Gazebo PMC - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702

Final URL: https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702

Published Time: 2026-11-11T03:16:13+00:00

Markdown Content:
## post by azeey 5 days ago

Hi Gazebo Community!

This week’s meeting was held on November 9, 2026 7:00 PM and the following is a summary:

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-pmc-business-1)PMC Business

*   **Meeting Time Change**: The PMC formally decided to change the weekly meeting time to 19:00 UTC due to daylight saving time (passed with 9 votes in favor).

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-new-agenda-items-2)New agenda items

*   **Updated GenAI Guidance**: Reviewed the [updated GenAI contribution guidance](https://github.com/openrobotics/osra-policies-and-procedures/pull/19), inspired by the [ROS project’s AI-assisted contribution guidelines](https://discourse.openrobotics.org/t/guidelines-for-ai-assisted-contributions-in-the-ros-project/55903). AI use disclosure is now required in pull request descriptions (to help reviewers prioritize and approach reviews) and optional in individual commit messages, and the PR template will be updated accordingly. Contributors are also discouraged from dumping raw LLM-generated content to respect maintainers’ time.
*   **Jenkins Server Upgrade**: Upgraded the `build.osrfoundation.org` Jenkins instance with security patches, UI updates (such as relocated management buttons), and a build timeout plugin.
*   **Tutorial Party Planning**: Discussed preparations for the upcoming tutorial party on February 24, 2027 to review documentation and filter out non-essential pages, with planning meetings to be scheduled in early January. Adding metadata tags to each tutorial document was suggested to distinguish static pages from those requiring testing or multiple reviews.

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-updates-3)Updates

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-infrastructure-buildfarm-4)Infrastructure & Buildfarm

*   **Fortress macOS ARM64 Crash & Support End of Life**: Investigated a test crash in `INTEGRATION_twoProcsPubSub` (`PubSubWrongTypesOnSubscription`) on macOS arm64 in `ign-transport11` ([gz-transport#998](https://github.com/gazebosim/gz-transport/issues/998)). As noted in the [early end-of-support announcement for Gazebo Harmonic and Fortress on macOS](https://discourse.openrobotics.org/t/early-end-of-support-of-gazebo-harmonic-fortress-on-macos/59605), macOS support and Homebrew formulas are scheduled to drop on January 10, 2027, and the team agreed to disable the crashing test on macOS to unblock Fortress.
*   **Pixi Tool Migration to Python**: Opened the first Python implementation of the Pixi Windows `.bat` scripts ([release-tools#1583](https://github.com/gazebo-tooling/release-tools/pull/1583)) for high-level design review as a step toward macOS support and shared cross-platform tooling across Windows, macOS, and Linux.

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-rendering-gui-5)Rendering & GUI

*   **Vulkan Headless Support & Large Simulation Fixes**: Updated `ogre-2.3` packages with Vulkan headless support ([ogre-2.3-release PRs](https://github.com/gazebo-forks/ogre-2.3-release/pulls)), incorporating an upstream patch for a crash when running headless without a monitor. Also iterating on `gz-gui` patches ([gz-gui#798](https://github.com/gazebosim/gz-gui/pull/798)) to fix a rendering race condition that previously caused issues when running large simulations such as the Jetty demo world and warehouse; this will be tested on other render backends and rebased against an overlapping shutdown serialization PR.
*   **Depth Camera Near and Far Clipping Planes**: Opened PRs in [gz-rendering#1418](https://github.com/gazebosim/gz-rendering/pull/1418) and [gz-sensors#701](https://github.com/gazebosim/gz-sensors/pull/701) to support SDF `//camera/depth/camera/near` and `far` clipping planes. This enables simulating sensor dead zones (e.g., RealSense or Kinect) while moving clipping to the GPU to eliminate manual CPU-side data loops.

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-09/59702#p-120190-simulation-physics-messages-6)Simulation, Physics & Messages

*   **Dynamic Detachable Joint Plugin**: Cleaned up and extended a community-contributed detachable joint plugin for attaching arbitrary objects at runtime ([gz-sim#4185](https://github.com/gazebosim/gz-sim/pull/4185)), adding fixes for startup, nested models, reset, and deletion. For the accompanying message update ([gz-msgs#640](https://github.com/gazebosim/gz-msgs/pull/640)), the team agreed to add a header field for future extensibility.
*   **Convex Mesh Assertions (`//mesh/@assert_convex`)**: Opened PRs across [sdformat#1736](https://github.com/gazebosim/sdformat/pull/1736), [gz-common#957](https://github.com/gazebosim/gz-common/pull/957), and Bullet-Featherstone in [gz-physics#1146](https://github.com/gazebosim/gz-physics/pull/1146) so users can declare pre-decomposed convex meshes and skip convex decomposition checks on startup. The team also discussed opening an issue in `gz-math` to explore moving `Mesh` data structures to gz-math so they can be used in `libsdformat`.

As always, the meeting notes are available at [![Image 1: :classical_building:](https://emoji.discourse-cdn.com/noto/classical_building.png?v=16) Gazebo PMC meeting weekly agenda - Google Docs](https://docs.google.com/document/d/1RpVMkwiKqXKnDjqtkviz4qp73oehivf4Z1x-fTITgZY/).

The next Gazebo PMC meeting will be on Tomorrow 7:00 PM  
 (See [Open Source Robotics Foundation official events](https://calendar.google.com/calendar/u/0/embed?src=agf3kajirket8khktupm9go748@group.calendar.google.com&ctz=UTC))
