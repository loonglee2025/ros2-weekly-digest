Title: Gazebo PMC Meeting Minutes 2026-11-02 - Gazebo / Gazebo PMC - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501

Final URL: https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501

Published Time: 2026-11-03T22:37:38+00:00

Markdown Content:
## post by azeey 5 days ago

Hi Gazebo Community!

This week’s meeting was held on November 2, 2026 7:00 PM and the following is a summary:

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-pmc-business-1)PMC Business

*   Following the end of Daylight Saving Time in the US, the PMC is voting asynchronously to move the weekly meeting time to 19:00 UTC to preserve the existing local meeting time. Because the OSRA TGC charter strictly requires meetings to be scheduled in UTC, a formal vote is held each time Daylight Saving Time begins or ends.

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-new-agenda-items-2)New agenda items

*   **Maintainer Audit & Rebalancing**: Phase 2 of the [Gazebo Maintainer Audit & Rebalancing Workspace (2026)](https://docs.google.com/spreadsheets/d/1Dk0cYyfQ-Ig1VztV74WaAkqRf-fdvgduxQHkhMWnfD4/edit?gid=0#gid=0) is complete, with primary and secondary maintainers now assigned and balanced across nearly all Gazebo repositories (including updated primary/secondary assignments for `gz-common` and `gz-gui`). A summary of the changes will be shared so maintainers can update `package.xml` and `CODEOWNERS` files across their repositories.
*   **Multi-Repository Chained Contributions & AI Workflows**: The PMC discussed how to handle large contributions that open multiple chained pull requests simultaneously across several repositories without a prior design discussion (see [gazebosim/gz-sensors#690](https://github.com/gazebosim/gz-sensors/issues/690)): 
    *   **Review bandwidth & CI load**: Maintainers want to welcome and retain enthusiastic contributors while setting realistic expectations around review bandwidth and avoiding excessive buildfarm CI load from large stacks of simultaneous PRs or draft PRs.
    *   **AI tooling & federated repositories**: Participants discussed whether Gazebo’s federated repository layout creates friction for modern AI-assisted workflows. Automated review tools like CodeRabbit (free for open-source projects and able to track multi-repo context) were discussed alongside concerns about adding extra barriers and AI-generated code comments drifting out of sync with implementation details. Using `AGENTS.md` files to guide contributors was also suggested, though security and cross-directory contamination concerns were raised in favor of opt-in mechanisms like skills or pre-commit hooks.
    *   **Next steps**: While a formal policy change was deferred for further discussion, suggested improvements include updating the contributor guidelines to encourage upfront design discussions for cross-repository features and preventing automatic CI runs on draft PRs.

## [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-updates-3)Updates

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-simulation-physics-c20-4)Simulation, Physics & C++20

*   **Kinematic mode**: Most kinematic mode changes have been backported to Jetty, including `dartsim` joint DoF index validation ([gazebosim/gz-physics#1165](https://github.com/gazebosim/gz-physics/pull/1165), merged), while `TimelinePublisher` system backports remain in review for Ionic ([gazebosim/gz-sim#4096](https://github.com/gazebosim/gz-sim/pull/4096)) and Harmonic ([gazebosim/gz-sim#4097](https://github.com/gazebosim/gz-sim/pull/4097)). Additionally, a new feature and parameter to optionally disable contacts while in kinematic mode ([gazebosim/gz-physics#1139](https://github.com/gazebosim/gz-physics/pull/1139), [gazebosim/gz-sim#4101](https://github.com/gazebosim/gz-sim/pull/4101)) improved real-time factor performance from roughly 30% to 90%.
*   **C++20 migration** ([gazebosim/gz-cmake#580](https://github.com/gazebosim/gz-cmake/issues/580)): Merged a Rotary change in `gz-cmake` to use `CMAKE_CXX_STANDARD` for `cppcheck` instead of a hardcoded standard ([gazebosim/gz-cmake#611](https://github.com/gazebosim/gz-cmake/pull/611)). An upstream `ogre-next` PR to make `GpuProgramParameters` compile under C++20 was also shared in the written notes and is currently in review ([OGRECave/ogre-next#596](https://github.com/OGRECave/ogre-next/pull/596)).
*   **Multi-physics & Zenoh CI testing in `gz-sim`**: Two Rotary PRs are open for review to run `gz-sim` integration tests across multiple physics engines ([gazebosim/gz-sim#4100](https://github.com/gazebosim/gz-sim/pull/4100)) and to test Zenoh as the default transport backend on Ubuntu Resolute CI ([gazebosim/gz-sim#4085](https://github.com/gazebosim/gz-sim/pull/4085)).

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-releases-5)Releases

*   **`gz-physics`**: New releases prepared across distributions: 9.6.0 for Jetty ([gazebosim/gz-physics#1168](https://github.com/gazebosim/gz-physics/pull/1168)), 8.5.0 for Ionic ([gazebosim/gz-physics#1169](https://github.com/gazebosim/gz-physics/pull/1169)), 7.9.0 for Harmonic ([gazebosim/gz-physics#1170](https://github.com/gazebosim/gz-physics/pull/1170)), and 5.4.1 for Fortress ([gazebosim/gz-physics#1171](https://github.com/gazebosim/gz-physics/pull/1171)).
*   **`gz-sim`**: Version 10.6.0 for Jetty is in progress ([gazebosim/gz-sim#4167](https://github.com/gazebosim/gz-sim/pull/4167)).

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-infrastructure-buildfarm-packaging-6)Infrastructure, Buildfarm & Packaging

*   **Buildfarm warnings & Homebrew bottles**: Ongoing investigations continue into CMake, `trimesh` deprecation, and unused variable warnings ([osrf/buildfarm-tools#287](https://github.com/osrf/buildfarm-tools/issues/287#issuecomment-6579053954)). This includes removing an unused `BUILD_DOCS` CMake variable in `gz-plugin` Homebrew builds caused by [gazebo-tooling/release-tools#1574](https://github.com/gazebo-tooling/release-tools/pull/1574), with proposed fixes in [osrf/homebrew-simulation#3631](https://github.com/osrf/homebrew-simulation/pull/3631) and [gazebo-tooling/release-tools#1579](https://github.com/gazebo-tooling/release-tools/pull/1579). Separately, a malfunctioning Homebrew bottle build machine is being troubleshot.
*   **Bazel Central Registry (BCR)**: A PR in `gz-sensors` ([gazebosim/gz-sensors#658](https://github.com/gazebosim/gz-sensors/pull/658)) disables publishing pre-releases to BCR so that only stable tags are submitted, reducing unnecessary review churn for BCR maintainers before upcoming pre-releases are tagged.

### [](https://discourse.openrobotics.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501#p-119904-community-gsoc-7)Community & GSoC

*   **GSoC 2026 & Community Meeting**: The GSoC 2026 final report on scalable multi-robot simulation in ROS 2 and Gazebo is now live ([Discourse post](https://discourse.openrobotics.org/t/gsoc-2026-scalable-multi-robot-simulation-in-ros-2-and-gazebo/59454)), and slides from last week’s community meeting are available.

As always, the meeting notes are available at [![Image 1: :classical_building:](https://emoji.discourse-cdn.com/noto/classical_building.png?v=16) Gazebo PMC meeting weekly agenda - Google Docs](https://docs.google.com/document/d/1RpVMkwiKqXKnDjqtkviz4qp73oehivf4Z1x-fTITgZY/).

The next Gazebo PMC meeting will be on Tomorrow 7:00 PM  
 (See [Open Source Robotics Foundation official events](https://calendar.google.com/calendar/u/0/embed?src=agf3kajirket8khktupm9go748@group.calendar.google.com&ctz=UTC))
