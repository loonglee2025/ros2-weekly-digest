#!/usr/bin/python3
import subprocess
msg = """**ROS2 Weekly Digest · 2026-11-30 → 2026-12-06**

8 条关键信号 · 正文 1973 汉字

- **交班周**：Kilted 11/30 最后一次 sync（4 新包、92 更新，18 个月 1800+ 包）正式 EOL，Gazebo Ionic 同周退场；Lyrical 12/4 以「132 新包 + 632 更新」完成定版
- **Qt 抽象键误落 Qt5**：Resolute 上的 rosdep 覆写撤回后，回滚 5 条发行记录（mapviz、moveit_task_constructor、imu_tools、scenario_execution）并补 CI 测试
- **安全披露转向**：PMC 12/1 讨论弃用 security 邮箱改走公开 issue——自动化工具发现太快，embargo 已难维持；上周 23 个 GHSA 至今无描述
- **tf2 并发修复**：geometry2#1023 修 TSan 抓到的帧表数据竞争；TransformListener 专用线程改为在节点 context 内 spin
- **rclcpp 33.2.1**：callback group 弱指针从不清理致长跑内存增长；定时器 reset 后不重排堆、reset 定时器静默失效
- **共享内存推进**：社区 ros2_shm_sensor_transport 把图像/点云载荷留在 POSIX 环缓冲；rmw_fastrtps 修 buffer topic 泄漏；SHM 扩容次日回滚
- **AI 治理落地**：ros2_control 把 AGENTS.md 写进仓库（禁 AI 署名、PR 描述必须人写）；PMC 共识：纯 AI 生成且不值得修的 PR 直接关
- **REP 159 草案**：rosdistro 支持 distro 继承，Gazebo 与 ROS 可共用 buildfarm、企业可叠自有时间线

飞书文档：https://wjpdq899i0ok.jp.larksuite.com/docx/RhsKdOe6qonzqVxP3msj52VLprd
GitHub 提交：https://github.com/loonglee2025/ros2-weekly-digest/commit/c97df4d"""

r = subprocess.run(['lark-cli','im','+messages-send','--as','bot',
                    '--chat-id','oc_8c4d4abac01cf27038af2a1a90e9a640',
                    '--markdown', msg],
                   capture_output=True, text=True)
print("rc=", r.returncode)
print(r.stdout[-1200:])
print("ERR:", r.stderr[-400:])
