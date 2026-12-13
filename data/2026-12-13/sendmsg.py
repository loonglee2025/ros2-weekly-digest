import subprocess, os

os.remove('/home/hermes/ros2-weekly-digest/reports/.lark_payload_2026-12-13.md')

msg = """**ROS2 技术周报 · 2026-12-07 至 2026-12-13**

本周是补丁与减法周：Lyrical 定版后首个补丁周期，rclpy／rclcpp／geometry2／rosbag2／rcl 同时发包；rosdistro 首次下架 Rolling 17 个 + Lyrical 28 个从未构建成功的仓库。

**关键信号 8 条**
1. Fast-DDS 一次合入 4 个 GHSA（加密 token 越权投递 + Discovery Server 崩溃），仍全部未公开
2. 日志子系统重构需求定稿：可见日志慢订阅者贵 5 倍、不 ack 贵 150 倍，原型 1 万行
3. Nav2 Lyrical 1.5.4 整体回退已发布的 breaking API（On Goal Received Callback）
4. rosdistro 主动做减法：45 个「从未构建成功」仓库下架
5. tf2_shm：一机一份 TF 历史，19.7 µs vs 8.01 ms，并撞出 nav2 竞态
6. 补丁周：五个核心包同时发包，修的均为长跑慢性缺陷
7. PMC 三条收紧：CI 全绿才合、EOL 退出测试仓、两个 WG 换章程
8. Gazebo：内嵌 Bevy 8.7× RTF vs Ogre 5.5×，Frame ID 设计 RFC（AI 辅助）

正文 1997 汉字（上限 2000）

飞书文档
https://wjpdq899i0ok.jp.larksuite.com/docx/XkoUd0jh2o2U5exo1eoj9yrNpse

GitHub 提交
https://github.com/loonglee2025/ros2-weekly-digest/commit/29f49f00113ca41e124e646f4b96580e42e0ac11"""

r = subprocess.run(['lark-cli', 'im', '+messages-send', '--as', 'bot',
                    '--chat-id', 'oc_8c4d4abac01cf27038af2a1a90e9a640',
                    '--markdown', msg], capture_output=True, text=True)
print('rc', r.returncode)
print(r.stdout[-800:])
print('ERR', r.stderr[-500:])
