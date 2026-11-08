#!/usr/bin/env python3
import os, subprocess

REPORT = os.path.expanduser("~/ros2-weekly-digest/reports/2026-11-08-weekly.md")
print("report exists:", os.path.exists(REPORT), os.path.getsize(REPORT))

DOC = "https://wjpdq899i0ok.jp.larksuite.com/docx/WCKSdJJUCor2mOxygy4jKLNfpOc"
COMMIT = "https://github.com/loonglee2025/ros2-weekly-digest/commit/0f67969a78de08e01c9b73728bd077264934b512"

body = f"""**ROS2 技术周报 — 2026-11-02 至 2026-11-08**

总判断：能力在往前推，接口在往回砍。

**本周 6 条关键信号**

1. 零拷贝第一次以产品形态落地：ZED ROS 2 Wrapper 5.6 用 `rosidl::Buffer` + CUDA 后端发标准消息，点云延迟最多降 61%，自动 CPU 回退（IPC 订阅只能拿 CPU 数据）。同时 REP-0157 与 Buffer 两套内存模型面临「只留一个」的清算。
2. 服务路径成缺陷集中区：`rmw_zenoh` 畸形请求可让服务端进程直接退出；`rmw_fastrtps` 只等 100 ms 就把响应丢掉、客户端永久等待；Connext 同 participant 本地匹配不保证（最长 16 ms）。
3. Rolling 删减季：topic statistics 移除（约 2400 行、单节点编译 6.32 s → 4.91 s，−22%，无弃用期）+ `ament_cppcheck` 八仓同步摘除 + 死 API 清理；路线图第一优先级是 build times 与 code cleanup。
4. `ros2_control` 在 Lyrical 标记 stable：Handle/export API 移除、`StateInterface` 不能再从 `double*` 构造 → 所有硬件插件需改并重编；`jtc` 的 `goal_time` 默认 10 s 且语义变更、`joint_state_broadcaster` 不再发 `dynamic_joint_states`。
5. 仿真实时因子迁移：kinematic 模式可选禁用接触把 RTF 从约 30% 提到约 90%；Harmonic/Fortress 将于 2027-01-10 停止 macOS 支持（freeimage CVE + Qt5 EOL）。
6. 治理三线并行：committer 投票因参与度不足重投（新增 Maurice，scope rclcpp）；rosdistro 发现 CC-BY-NC-ND / 非 OSI 许可文件，OSRA 缺 IP 政策；Gazebo 讨论多仓链式 PR 与 AI 工具，倾向「draft PR 不自动跑 CI」+ opt-in 的 `AGENTS.md`。

仍未闭环：Fast-DDS 最新 release 仍为 v2.14.7（2026-09-08），连续第六期拿不到安全补丁，三个 GHSA 均未公开；Lyrical sync 仍被约 15 个回归包卡住。

**完整周报（飞书文档）**
{DOC}

**GitHub 提交**
{COMMIT}
"""

cmd = ["lark-cli", "im", "+messages-send", "--as", "bot",
       "--chat-id", "oc_8c4d4abac01cf27038af2a1a90e9a640",
       "--markdown", body]
r = subprocess.run(cmd, text=True, capture_output=True)
print("rc =", r.returncode)
print(r.stdout[-1200:])
print(r.stderr[-500:])
