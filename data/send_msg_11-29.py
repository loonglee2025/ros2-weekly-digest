#!/usr/bin/env python3
import subprocess, json

text = """**ROS2 Weekly Digest - 2026-11-29**（覆盖 11/23–11/29）

关键信号 **8 条**｜正文 **1978 汉字**（计字口径 2507）

1. 核心弃用债被 AI 代理集中清偿：rcl/rclcpp/rclpy/launch/rosbag2/geometry2/rosidl 近 20 个 PR 删 Lyrical 期弃用 API，抽查 6 个均注明 Claude Opus 5.5 定位删除，Rolling 编译会断
2. Fast-DDS 三日内连发 4 个版本（2.14.8/2.6.13/3.2.6/3.6.3）结清 23 个 GHSA，结束 11 周空窗；fastrtps 2.14.8-1 已进 jazzy，但 GHSA 页面仍 404
3. buffer 进 rosbag2 原型：CUDA 1920x1080@30Hz 的 publish() 4.6 ms → 0.14 ms
4. Kilted 11/30 最后一次 sync 后 EOL（+17 票通过，18 个月累计 1800 余包）
5. Rolling 切 Ubuntu 26.04，ros-rolling-desktop 暂装不上，需走 ros-testing
6. `ros2 topic hz` 换 EventsExecutor：20 kHz 由误读 4.9 kHz 修正到 18.4–19.1 kHz
7. rclcpp 修 reentrant 回调组被串行化；rclpy 修 EventsExecutor 派发
8. 日志子系统重设计（12/8 演示）；多 schema 同话题的工具语义将统一

飞书文档：https://wjpdq899i0ok.jp.larksuite.com/docx/CPb6d020jokYAwxoxcPjMhU6psp

GitHub：本地已提交 `ad5a4c7`（reports/2026-11-29-weekly.md），push 因 token 失效待补推
https://github.com/loonglee2025/ros2-weekly-digest"""

cmd = ["lark-cli", "im", "+messages-send", "--as", "bot",
       "--chat-id", "oc_8c4d4abac01cf27038af2a1a90e9a640",
       "--markdown", text]
r = subprocess.run(cmd, capture_output=True, text=True)
print("rc", r.returncode)
print(r.stdout[-1200:])
print(r.stderr[-800:])
