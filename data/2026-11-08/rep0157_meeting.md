Title: Dedicated meeting to discuss REP 0157: Wednesday, 4 November 2026 - Projects - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331

Final URL: https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331

Published Time: 2026-10-29T14:45:09+00:00

Markdown Content:
## post by ahcorde on Oct 29

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026-1)Dedicated meeting to discuss REP 0157: Wednesday, 4 November 2026

Hi everyone,

At the **ROS 2 PMC meeting on 27 October 2026** we discussed **REP 0157**. There is a lot to cover, so the PMC agreed to hold a **dedicated meeting** on this REP. Anyone interested in REP 0157 is welcome to join.

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-what-is-rep-0157-2)What is REP 0157?

REP 0157 redesigns the `rosidl` messaging system so that ROS 2 gets native, universal **zero-copy transport across process boundaries** with minimal overhead.

*   **Key features:** language-agnostic memory layouts, strict message constraints, and standardizing on **XCDRv1** as the in-memory representation.
*   **Compatibility:** designed to be backward compatible, with support for **C, C++ and Python**.
*   **Implementation:** groups such as Ekumen-OS maintain experimental reference implementations and benchmarks to test constrained publisher and subscriber loans.

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-when-3)When

**Wednesday, 4 November 2026 at 9:30 AM PST** (17:30 UTC)

Your local time: November 4, 2026 5:30 PM

> Note: US daylight saving time ends on 1 November, so the meeting is at 9:30 PST (UTC-8).

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-where-4)Where

Meeting link: [Google Meet meeting](https://meet.google.com/wur-tjcw-aym)

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-background-material-5)Background material

Please review these before the meeting so we can make the most of the time:

*   **REP 0157 draft:**[reps/_posts/rep-0157:2026.md at main · openrobotics/reps · GitHub](https://github.com/openrobotics/reps/blob/main/_posts/rep-0157:2026.md)
*   **ROSCon 2026 talk:**[Breaking through the zero-copy bottleneck with REP-0157](https://vimeo.com/1235676412)

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-agenda-6)Agenda

1.   Short overview of REP 0157: goals, memory layout and message constraints
2.   Open questions and feedback raised during the 27 October PMC meeting
3.   Backward compatibility and the impact on C, C++ and Python users
4.   Status of the reference implementations and benchmarks
5.   Community feedback and discussion
6.   Next steps

## [](https://discourse.openrobotics.org/t/dedicated-meeting-to-discuss-rep-0157-wednesday-4-november-2026/59331#p-119668-how-to-contribute-7)How to contribute

If you can’t attend, or you want to raise something ahead of time, please reply in this thread or comment on the draft on GitHub. We will take written feedback into account during the meeting.

Notes from the meeting will be posted in this thread afterwards.

See you there!

## post by mjcarroll 4 days ago

Unclear if I can make it to the meeting, but wanted to forward a few high-level questions/comments.

**1. API migration**

The prototype puts the new types in a parallel namespace (`sensor_msgs::msg::experimental::Image`). The underlying question from [#22](https://github.com/openrobotics/reps/pull/22) is still open: should the view be an API-compatible drop-in with member access, or a distinct type with accessors and a deprecation cycle? See [William’s comment](https://github.com/openrobotics/reps/pull/22#discussion_r2825286378) and [Michel’s reply that this needs an executive decision](https://github.com/openrobotics/reps/pull/22#discussion_r2844274004).

Also, what is the plan for moving `experimental::` to the default?

**2. Relationship to rosidl::Buffer / buffer backends**

In January I [asked](https://github.com/openrobotics/reps/pull/22#issuecomment-3806165411) that this be reconciled with the native buffers work ([Discourse thread](https://discourse.openrobotics.org/t/working-prototype-of-native-buffers-accelerated-memory-transport/52399)). That work has since landed in rolling and Lyrical:

*   [rosidl#941](https://github.com/ros2/rosidl/pull/941) and [rosidl#944](https://github.com/ros2/rosidl/pull/944): the `rosidl_buffer`, `rosidl_buffer_backend` and backend registry packages
*   [rosidl_python#250](https://github.com/ros2/rosidl_python/pull/250): Python support
*   [rmw_fastrtps#867](https://github.com/ros2/rmw_fastrtps/pull/867): per-endpoint buffer-aware pub/sub

The two efforts overlap in a few places:

*   Both change the generated C++ type for `uint8[]`.
*   Both add loan or negotiation plumbing to rmw_fastrtps.
*   Both describe where memory lives: `rosidl_memory_t.attributes` in REP 157, and `BufferMemory` in [rosidl#990](https://github.com/ros2/rosidl/pull/990).

Can the REP state explicitly how the two relate? In particular could the `uint8[]` field of a 157 view be a `rosidl::Buffer` backed by the loaned region?

I’d like to end up with one model for memory location rather than two.

**3. Scope**

Is the REP meant to standardize only the rmw API additions and the type-support operation table? Or does it also cover the generated C++ and Python view APIs?

**4. Size and phasing**

The reference implementation is large. Not counting tests, it is roughly 45k lines, and only about 8k of that is generator code. Most of the rest is container runtimes for C, C++ and Python plus the XCDR library. The diffs against upstream Jazzy:

*   [rosidl](https://github.com/ros2/rosidl/compare/jazzy...Ekumen-OS:rosidl:3b97a05f3a69dd683d375e11fa1d359aeec38f75)
*   [rosidl_python](https://github.com/ros2/rosidl_python/compare/jazzy...Ekumen-OS:rosidl_python:f83e3319678d1447797164abc0104824705ebb18)
*   [rmw_fastrtps](https://github.com/ros2/rmw_fastrtps/compare/jazzy...Ekumen-OS:rmw_fastrtps:8f4a86302bbaba846cc374056d3380d7f5849625)
*   [all pinned forks](https://github.com/Ekumen-OS/zero_copy_rosidl/blob/980c2a5f2ef0eb8f1a8aea2b8959f656baf4cfe5/code/core/.repos/jazzy/patched.repos)

Some questions on phasing:

*   Could a first phase be C++ only? The [C message runtime](https://github.com/Ekumen-OS/rosidl/tree/3b97a05f3a69dd683d375e11fa1d359aeec38f75/rosidl_runtime_c/include/rosidl_runtime_c/experimental) and its generator don’t appear to be on the C++/Python path.
*   Could most of it live out of tree as experimental packages, with only the rmw, rcl and client library plumbing going into core repos?
*   Could [`xcdr_buffers`](https://github.com/Ekumen-OS/zero_copy_rosidl/tree/980c2a5f2ef0eb8f1a8aea2b8959f656baf4cfe5/code/rosidl_typesupport_xcdr/xcdr_buffers) use Fast CDR for the serialize/deserialize path instead of its own reader and writer?

## post by hidmic 4 days ago
