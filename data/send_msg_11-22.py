#!/usr/bin/env python3
import subprocess, os

msg = """**ROS2 技术周报 · 2026-11-16 至 2026-11-22**

关键信号 5 条 ｜ 正文 1987 汉字（英文/数字词 947）

1. **REP-0157 从议程变成路线图**：views 成一等概念、type support 拆成独立 REP、4–6 个月，buffer 降级为 addendum 待 PMC 投票。
2. **buffer 进主路径**：`ros2 topic hz --acceptable-buffer-backends`；rmw_fastrtps #962 修加速通道 GID（0/6 → 6/6）。
3. **MRPT/MOLA 一次 bloom 打崩三版**：jazzy 35 个回归全来自该家族，lyrical 73/79，humble 73/76；Kilted 0 回归。
4. **执行器与等待原语**：rclcpp #2702 starvation 修复重提（+Humble #3417）、#3415 修 spin_some；rmw_wait 语义变更的 Jazzy 回移被挂起。
5. **Fast-DDS 第八周不发版**（仍 v2.14.7）；macOS 上 SHM 5.7 ms 轮询 tick 被测出：2 kHz 只收 354–402 Hz，Cyclone 同场景 1998–2000 Hz。

飞书文档：https://wjpdq899i0ok.jp.larksuite.com/docx/HiivdkWpdox7xtxV8vrjP9Uqp3g

GitHub：本环境 GITHUB_TOKEN 已失效（API 与 push 均 401），本地已提交 248995b，尚未推送到 loonglee2025/ros2-weekly-digest，待补推。"""

cmd = ["lark-cli", "im", "+messages-send", "--as", "bot",
       "--chat-id", "oc_8c4d4abac01cf27038af2a1a90e9a640",
       "--markdown", msg]
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
print("rc", r.returncode)
print(r.stdout[-1500:])
print("ERR", r.stderr[-800:])
