Title: Build ROS 2 Lyrical with Bazel: new ROS Central Registry release and a call for a working group - Projects - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532

Final URL: https://discourse.openrobotics.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532

Published Time: 2026-11-04T09:54:25+00:00

Markdown Content:
## post by ahcorde 4 days ago

Hi everyone,

[@Andrew_Symington](https://discourse.openrobotics.org/u/andrew_symington) shared some exciting news on Zulip that deserves a wider audience: a new release of the **ROS Central Registry (RCR)**, `lyrical.2026-10-05.rcr.0`, is available at **[https://bazel.ros.org](https://bazel.ros.org/)**.

The RCR is a community Bazel build for ROS, from Lyrical onward. It’s designed to **complement colcon, pixi and other build tools, not replace them**. It’s still a proof of concept, and community adoption and involvement will decide its future.

## [](https://discourse.openrobotics.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532#p-119945-why-bazel-1)Why Bazel

As teams and projects grow, there are good reasons to consider Bazel for build orchestration. Andrew covers them in the [ROSCon 2026 talk](https://vimeo.com/1233910907). Several open-source Bazel rule sets for ROS already exist, and some companies maintain their own private ones. The RCR is an effort to consolidate this work.

It uses Bazel modules for federation, and hermetic C++, Python and Rust toolchains for determinism.

## [](https://discourse.openrobotics.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532#p-119945-whats-in-this-release-2)What’s in this release

*   **Packages:** a lot of rosdistro is working, including message pipelines, nodes, components, launch, rviz2, MoveIt, Nav2 and Gazebo
*   **Platforms:** Linux (aarch64 and x86_64) and macOS (aarch64)
*   **GUIs:** Qt 6 built from source
*   **Build cache:** Intrinsic provides a read-only GCS-backed cache, which CI warms on every commit to `main`, to keep builds fast by default. If you’d rather build everything locally, edit `.bazelrc` before building.

## [](https://discourse.openrobotics.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532#p-119945-try-it-3)Try it

*   **Example repo to get started:**[GitHub - asymingt/rcr-example: Repo with simple examples showcasing features of the ROS Central Registry (RCR) · GitHub](https://github.com/asymingt/rcr-example)
*   **Package index:**[https://bazel.ros.org](https://bazel.ros.org/)
*   **Tooling and modules (open PRs here):**[GitHub - openrobotics/ros-central-registry: ROS packages as Bazel modules · GitHub](https://github.com/openrobotics/ros-central-registry)
*   **Package index source:**[GitHub - openrobotics/rcr-frontend: Website for the ROS Central Registry · GitHub](https://github.com/openrobotics/rcr-frontend)

## [](https://discourse.openrobotics.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532#p-119945-get-involved-4)Get involved

There are likely still bugs, and patching, rollup and release tooling is in place to fix them. To contribute a fix, read the docs in the [ros-central-registry](https://github.com/openrobotics/ros-central-registry) repo, or point your agentic coding tool at `AGENTS.md` and the `.agent/skills` folder. They explain how to provision a workspace, vendor a package, fix the source and roll up a patch. CI checks that no breaking changes are introduced.

**Andrew intends to start a working group** to coordinate developers and maintainers. If you’re interested in joining, send [@Andrew_Symington](https://discourse.openrobotics.org/u/andrew_symington) a DM to be added to the list.

This work builds on a lot of previous effort, notably by the Bazel team and by Milan Vukov through [`rules_ros2`](https://github.com/mvukov/rules_ros2). Andrew specifically recognizes Milan’s design for the IDL aspects that traverse message dependency chains to generate language bindings, one of the hardest parts to get right.

Thanks, Andrew, for all this work!

Alejandro

read  4 min

## post by gavanderhoorn 4 days ago

how realistic is this?

Maintenance of the mentioned tools is already quite challenging (I’m not directly involved, but based on observations).

Wouldn’t all effort _not_ going towards the established tools essentially complicate that even further? Less potential contributors, less interactions, less users, etc. If someone is happily using this new alternative, why bother ‘caring’ about anything else?

Or do we assume the target audience (ie: those that have expressed or are interested in Bazel) would not fall in the potential contributors pool anyway?

## post by clalancette 4 days ago

## post by Andrew_Symington 4 days ago

## post by Andrew_Symington 4 days ago

## post by Rayman 2 days ago
