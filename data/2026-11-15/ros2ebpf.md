Title: Ros2ebpf: topic/service rates and drop indicators for every ROS 2 process on a host, via eBPF, no rebuild or restart - Projects - Open Robotics Discourse

URL Source: https://discourse.ros.org/t/ros2ebpf-topic-service-rates-and-drop-indicators-for-every-ros-2-process-on-a-host-via-ebpf-no-rebuild-or-restart/59744

Final URL: https://discourse.openrobotics.org/t/ros2ebpf-topic-service-rates-and-drop-indicators-for-every-ros-2-process-on-a-host-via-ebpf-no-rebuild-or-restart/59744

Published Time: 2026-11-13T04:54:37+00:00

Markdown Content:
Sharing a new project: **ros2ebpf**![Image 1: :honeybee:](https://emoji.discourse-cdn.com/noto/honeybee.png?v=16) — ROS 2 full observability statistics empowered by eBPF.

[![Image 2: ros2ebpf_architecture_flow](https://us1.discourse-cdn.com/flex022/uploads/ros/optimized/3X/c/e/cebf02ba2f37083d6278b2d2efa8cea7f5c93092_2_690x497.png)](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/c/e/cebf02ba2f37083d6278b2d2efa8cea7f5c93092.png "ros2ebpf_architecture_flow")

The idea is simple: instead of subscribing, preloading, or instrumenting nodes, attach **eBPF uprobes to the `librmw_implementation.so` that ships with ROS 2**. Every `rmw_publish`, `rmw_take_with_info`, `rmw_send_request`, … entry point gets counted in a kernel map, and a small daemon exports the counters as Prometheus metrics. Nothing about the nodes changes: no rebuild, no restart, no `LD_PRELOAD`, no extra subscriptions on the DDS wire.

```
ROS 2 node ──► librcl ──► librmw_implementation.so ──► vendor rmw (Fast DDS, Cyclone, …)
                                   │ uprobe on rmw_publish / rmw_take_with_info / rmw_send_request …
                                   ▼
                        BPF program: 1 hash lookup + atomic add per call
                                   │
                        BPF maps pinned in /sys/fs/bpf/ros2ebpf
                                   │
   ros2ebpfd ──── identity from /proc/<pid> (comm, ROS_DOMAIN_ID, container) ──► processes map
       │
       ├── :9477/metrics          (Prometheus text)
       └── /run/ros2ebpf/control.sock  (ros2 ebpf status / enable / disable / top / monitor …)
```

**![Image 3: :magnifying_glass_tilted_left:](https://emoji.discourse-cdn.com/noto/magnifying_glass_tilted_left.png?v=16) What you get.** Publish / take / service-call counters per `(host, domain_id, comm, topic|service)`, drop indicators, inter-publish interval histograms, optional sequence-gap tracking, and a `ros2_process_info` series with pid, RMW, container id and `ROS_LOCALHOST_ONLY`. The daemon never computes a rate — counters go out, Prometheus does the math.

**![Image 4: :package:](https://emoji.discourse-cdn.com/noto/package.png?v=16) Works on stock binaries.** Debian ROS 2 packages from Humble through Rolling, any RMW, any client library (rclcpp, rclpy, rclc — they all go through the same shim). Nodes running in containers are discovered automatically through `/proc`, so the daemon can run in its own container and watch nodes anywhere on the host.

**![Image 5: :play_or_pause_button:](https://emoji.discourse-cdn.com/noto/play_or_pause_button.png?v=16) On demand, like `ros2 daemon`.** Every probed call pays a little in the kernel, so `ros2ebpfd` is meant to be started when you want to look at a robot and stopped when you’re done:

```
ros2 ebpf start          # spawns ros2ebpfd via sudo -n, waits until healthy
ros2 ebpf top --once     # live rates in a table
ros2 ebpf monitor        # k9s-style TUI: endpoints, processes, daemon health
ros2 ebpf stop           # counters stay in pinned maps across stop/start
```

**![Image 6: :robot:](https://emoji.discourse-cdn.com/noto/robot.png?v=16) Robots and fleets.** One daemon per Linux host, a robot is a set of hosts, a fleet is a set of robots. The repo ships Grafana Alloy config for per-robot collection with `remote_write`, Prometheus alert rules (expected-rate floors, cross-host loss, missing takers), Grafana dashboards (fleet / robot / host / daemon health) and a Kubernetes DaemonSet for whole-cluster statistics. `ros2 ebpf status --robot amr-07` gives one row per host.

**![Image 7: :warning:](https://emoji.discourse-cdn.com/noto/warning.png?v=16) Limitations (honest list).** Intra-process publishes bypass `rmw_publish` and aren’t counted yet (phase 2: `rclcpp_intra_publish` tracepoint).

**![Image 8: :test_tube:](https://emoji.discourse-cdn.com/noto/test_tube.png?v=16) Status.** Follows Rolling only for now; CI builds mainline from source and runs an end-to-end test (daemon in a container probing nodes in another container and on the host) on every commit. Not on the build farm yet, so it’s a colcon workspace build today.

Feedback very welcome, especially from anyone running a from-source ROS build or an exotic kernel ![Image 9: :folded_hands:](https://emoji.discourse-cdn.com/noto/folded_hands.png?v=16)

tomoya

[![Image 10: sanghoon_lee](https://sea2.discourse-cdn.com/flex022/user_avatar/discourse.openrobotics.org/sanghoon_lee/48/24914_2.png)](https://discourse.openrobotics.org/u/sanghoon_lee "sanghoon_lee")

read  4 min
