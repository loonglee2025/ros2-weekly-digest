
### ros2/rmw_fastrtps/pulls/962  rem=29
TITLE: Pass the publisher's endpoint info to buffer backends on the accelerated channel
state=closed merged_at=2026-11-17T08:42:55Z
BODY:
## Description

Fixes #961.

`take_buffer_aware` looked up `publisher_metadata` with the GID of the accelerated channel DataWriter, but it is keyed by the publisher GID from discovery, so the lookup missed and the backend received the channel's GID. It now gets the main publisher GID from the `PGID:` user data of the matched writer, as `message_info` already does (#927), and uses it for both the lookup and `message_info`. `rmw_take_sequence` goes through the same path.

### Is this user-facing behavior change?

Yes. Buffer backends now receive the publisher's GID and endpoint info for accelerated samples.

### Did you use Generative AI?

Yes, Claude Code (Claude Opus 5.5) wrote the fix and this description. Reviewed and tested by me.

### Additional Information

Test: ros2/system_tests#613, which fails on rolling and passes with this PR.

Endpoint GID received by the `test` backend, 3 samples from each of two publishers:

| | rolling (`6a17a7b`) | this PR |
|---|---|---|
| Same process | 0 of 6 match the publisher | 6 of 6 |
| Separate processes | 0 of 6 | 6 of 6 |

🤖 Generated with [Claude Code](https://claude.com/claude-code)



### ros2/ros2cli/pulls/1355  rem=28
TITLE: Add acceptable buffer backends option to topic hz
state=closed merged_at=2026-11-20T08:55:01Z
BODY:
## Description

Add `--acceptable-buffer-backends` to `ros2 topic hz`, allowing users to accept native buffers from specified backends or all installed backends using `any`.

When supplied, the option enables typed message reception and forwards the backend selection to the subscription. Rate measurement (`hz`) does not inspect buffer contents, allowing compatible publishers to avoid CPU payload fallback solely for monitoring. Omitting the option preserves existing behavior.

### Is this user-facing behavior change?

Yes. Users can opt into buffer-aware monitoring:

```bash
ros2 topic hz /camera/image --acceptable-buffer-backends any
ros2 topic hz /camera/image --acceptable-buffer-backends cuda,cpu
```
CPU remains implicitly acceptable. Other commands, including `echo`, are unchanged.

### Did you use Generative AI?

Yes. OpenAI Codex (GPT-6) assisted with implementation for this PR.



### ros2/rclcpp/pulls/3415  rem=27
TITLE: Fix EventsCBGExecutor spin_some and spin_all(0) executing only one entity
state=closed merged_at=2026-11-17T00:16:54Z
BODY:
## Description

`EventsCBGExecutor::spin_some()` and `spin_all(0)` executed one ready entity per call, and an entity added after its callback group needed up to three `spin_some()` calls before it was served.

Both changes are in `collect_and_execute_ready_events()`:

- A `max_duration` of 0 now means no time limit, as in `Executor::spin_some_impl()`. Before, the deadline was `start + 0`, so the loop stopped after the first entity.
- If the executed work requested a callback group resync, `spin_some()` resyncs and collects once more instead of returning. Before, the resync only ran at the start of the next call.

Fixes #3414

### Is this user-facing behavior change?

Yes. One `spin_some()` call now executes all events that were ready when it was called, and `spin_all(0)` runs until no work is left.

`spin_some()` can execute the same entity several times in one call, once per event that was queued at the start, like `rclcpp::experimental::executors::EventsExecutor`. The wait-set executors execute an entity once per call.

### Did you use Generative AI?

Yes, Claude Fable 5.2

### Additional Information

<!--
If applicable, provide any additional context or details about the changes.
-->



### ros-controls/ros2_control/pulls/3798  rem=26
TITLE: Respect the velocity limit beyond a soft limit in JointSoftLimiter
state=closed merged_at=2026-11-22T09:36:45Z
BODY:
## Description

When the previous position command is beyond a soft limit, `JointSoftLimiter` intersects the soft interval with the saturation limiter's velocity-reachable interval, and these never overlap. The fallback from #3275 then drops the saturation interval and uses only the soft one, so the command jumps straight to the soft limit, regardless of `max_velocity`.

As suggested in the issue, the hard limits now take precedence: if the intervals don't overlap, the command is set to the bound of the velocity-reachable interval closest to the soft interval. The joint then moves back towards the soft limit by at most `max_velocity * dt` per update. `lo == hi` in that case, so `std::clamp` still never gets `lo > hi`.

With the example from the issue (soft limit 1.40, `max_velocity` 1.0 rad/s, dt 10 ms, holding 1.45), the command is now 1.44 instead of 1.40.

Fixes #3796

### Is this user-facing behavior change?

Yes. A position command beyond a soft limit is now brought back at `max_velocity` instead of jumping to the soft limit in one update. Added to `doc/release_notes.rst`.

### Did you use Generative AI?

Yes, Claude Code (Claude Opus 5.5) wrote the fix, the test changes, the release note and this description.

### Additional Information

- New test `position_beyond_soft_limit_respects_velocity_limit` is the test from the issue, made exact (expects 1.44) and with the mirrored case at the lower soft limit. It fails on master and passes with the fix.
- Two existing tests asserted the jump: `position_soft_limits_no_overlap_with_velocity_reachable_range` (from #3275, as the issue notes) and the "soft limits more restrictive" step of `check_desired_position_only_cases`. In both, the previous command is seeded from desired = 2.0, beyond the 0.75 soft limit, with `max_velocity` 1.0 and a 1 s period. Their expectations now follow the velocity limit: 2.0 → 1.0 (instead of 0.75), then the next step to 0.0 (instead of -0.25), and -2.0 → -1.0.
- Tested in a `ros:rolling` container: `colcon test --packages-select joint_limits` gives 67 tests, 0 failures. `pre-commit run` passes on the changed files.
- I used the "move at `max_velocity`" option from the issue. The other option there (return at the spring/1°/s rate, like velocity commands) would also fit this spot, if you'd prefer it.

## TODOs

To send us a pull request, please:

- [x] Fork the repository.
- [x] Modify the source; please focus on the specific change you are contributing. If you also reformat all th


### ros-controls/ros2_controllers/pulls/2664  rem=25
TITLE: Cartesian Trajectory Controller
state=closed merged_at=2026-11-20T10:49:16Z
BODY:
## Description

Add `CartesianTrajectoryController`, a new package and JTC extension that accepts end-effector poses (`MultiDOFJointTrajectory`), interpolates them in Cartesian space, and converts them to smooth joint trajectories via differential inverse kinematics.

Related to Issue #2435 

### Background

Industrial motion primitives such as LIN (linear Cartesian move) require the end-effector to follow a straight-line path in task space. JTC operates exclusively in joint space: interpolating each joint angle independently produces curved, unpredictable Cartesian paths. Additionally, 3D orientation cannot be interpolated per-DOF (Euler angles suffer from gimbal lock); it requires quaternion SLERP, which JTC's joint-space interpolator does not provide.

### Approach

The controller subscribes to `~/cartesian_reference` and, for each incoming message:

1. **Constructs Cartesian waypoints**: the current end-effector pose (via FK) becomes waypoint 0; message poses follow. If the message carries `time_from_start`, it is used as given and must be strictly increasing; a first pose at `t = 0` (a planner's start state) is taken to be the current pose and skipped. Otherwise, segment durations are synthesized from `max_cartesian_speed` / `max_angular_speed`. Non-finite poses and zero quaternions reject the message.
2. **Builds a time-parameterized Cartesian path**: translation and the rotation angle share one C2 cubic spline (knot velocities solved by `fill_cubic_spline_velocities()`), seeded with the arm's current Cartesian velocity; orientation is SLERP along that angle, always on the shorter arc.
3. **Resamples and solves differential IK**: the path is sampled every `resample_dt`, and a damped least-squares IK step through the `kinematics_interface` plugin (KDL by default) produces the joint positions. The joint knot velocities are then solved with `fill_cubic_spline_velocities()` from the commanded state, so the trajectory is C2 within a chunk and velocity-continuous across chunks.
4. **Delegates to JTC**: the resulting `JointTrajectory` (with `header.stamp` carried over) is validated and handed to the base class via `add_new_trajectory_msg()`. JTC's real-time update loop executes it unchanged.

IK runs once per incoming message in the (non-RT) subscription callback, so the real-time control loop stays pure JTC. JTC's joint-space topic and action inputs are disabled.

### Is this user-facing behavior change?

Yes. Users can now load `car


### ros-navigation/navigation2/pulls/6780  rem=24
TITLE: Destroy costmap layers and the AMCL motion model before their loaders
state=closed merged_at=2026-11-17T19:13:00Z
BODY:
<!-- Please fill out the following pull request template for non-trivial changes to help us process your PR faster and more efficiently.-->

---

## Basic Info

| Info | Please fill out this column |
| ------ | ----------- |
| Ticket(s) this addresses   | none (found by reading the code, then confirmed at runtime) |
| Primary OS tested on | Ubuntu (`ros:rolling-ros-base` Docker image) |
| Robotic platform tested on | none, a small program that configures and destroys the nodes |
| Does this PR contain AI generated software? | Yes. It was written with Claude Code and checked by building `nav2_costmap_2d` and `nav2_amcl` from `main` and running a reproduction before and after the change, plus `ament_uncrustify` and `ament_cpplint` |
| Was this PR description generated by AI software? | Yes, written with Claude Code for me; I have checked the PR and the description myself |

---

## Description of contribution in a few bullet points

* Bug: destroying a configured `Costmap2DROS` or `AmclNode` without `on_cleanup()` prints
  ```
  Warning: class_loader.ClassLoader: SEVERE WARNING!!! Attempting to unload library while objects created by this loader exist in the heap! ... The library will NOT be unloaded.
  ```
  This happens, for example, when a bring-up fails, and in unit tests. In `nav2_mppi_controller`'s `controller_state_transition_test` it comes from `~Costmap2DROS` (checked with gdb). `optimizer_unit_tests` prints one per test, probably from the same source, but I did not trace those.
* Cause: both classes declare the plugin instances before the loader that created them, and have an empty destructor:
  * `Costmap2DROS`: `layered_costmap_` (owns the layer and filter plugins) before `plugin_loader_`
  * `AmclNode`: `motion_model_` before `plugin_loader_`

  `on_cleanup()` releases the instances, so the normal lifecycle path is fine.
* Fix: release the same member in the destructor as `on_cleanup()` does. One commit per package, so they are easy to split. The class layouts do not change, so this should be backportable. For `Costmap2DROS`, resetting `layered_costmap_` in the destructor body only moves its destruction a little earlier: it was already destroyed before `executor_thread_` and the publishers.
* Affected branches:

  | Branch | Affected | Patch applies | How checked |
  |---|---|---|---|
  | main | yes | this PR | reproduced, fix verified |
  | lyrical, kilted, jazzy, humble | yes (same member order, empty destructors) | yes, clean cherry-pick | by
