#!/usr/bin/env python3
import subprocess

MSG = """**ROS2 技术周报 2026-11-09 → 2026-11-15**

本周关键信号 7 条：

1. REP-0157 上周的空白补齐了，而且不是以纪要形式——follow-up 帖的「Where we left off」写明 11/4 的四条结论：新旧消息共存互操作、member/method 访问并存并最终弃用 member、序列化与中间件解耦（计划 Zenoh 原型）、小载荷零拷贝收益可忽略。11/16 议程第 4 项直指 rosidl buffer 集成与 loaned messages。但会议开在「Michel Hidalgo 离开之前」——主作者要走。
2. buffer 通道的第一笔语义债：rmw_zenoh 一次发布给每个副本都盖序列号，订阅端把别人的副本算成丢包（每个订阅者 118 条误报）。改在发布路径上分配一次号。
3. 文档层被整体重做：ros2_documentation 本周 25 次提交、15 次以「3di |」开头（外部承包商，与 Geoff/Tully 商定），新建 Framework > Middleware 章节、搜索从 Sphinx 内置换成 Pagefind、靠 meta 元数据做过滤维度。
4. Fast-DDS 一次合入 4 个 GHSA（TypeLookup service 数据竞争），加上周两个累计 6 个已合入、全部未公开，最新 release 仍是 2026-09-08 的 v2.14.7——连续第七期下游拿不到补丁。同周 OSRF 宣布制定应对欧盟 CRA 的安全策略。
5. 执行器 / 定时器 / 图缓存三个「时间与可见性」修复：MultiThreadedExecutor 忙组空转（测试实测 2507 次，预期小于 20）、rcl 新增 timer schedule-change 回调让定时器在 /clock 回跳后重排、rmw_cyclonedds 在 create 返回前同步写图缓存。
6. ros2_control：链式控制器互相声明接口导致无限递归 SIGSEGV（#3699）；控制器管理器时钟解析收敛到每周期一次（30 控制器 −25%，每控制器每周期约 60 ns）；摘掉 libstatistics_collector 依赖。
7. 观测性从库内搬到内核：ros2ebpf 把 uprobe 挂在 librmw_implementation.so 的 rmw_publish/rmw_take 上，内核计数 + Prometheus 导出，不用重编重启，任意 RMW / 任意客户端库 / 容器内进程均可——这是上期删掉 topic statistics 之后出现的第三种答案。

发行节奏：rosdistro 107 次提交 / 81 次 bloom / 35 个包（上期 153/150/43）。Lyrical 回归从约 15 个降到 3 个（canopen、dynamixel_hardware_interface、open_manipulator_bringup），Jazzy 11/13 以 752 包零回归完成 sync，Humble 排在 11/16（10 个回归经 proxsuite 修掉），Kilted 只剩 1 个但 11/30 EOL。PlotJuggler 被维护者从 Rolling 移除。

飞书文档（完整版）：
https://wjpdq899i0ok.jp.larksuite.com/docx/VFoQderzFoWNZOxCxmsjsreXphh

GitHub 提交：
https://github.com/loonglee2025/ros2-weekly-digest/commit/6b7d38acf0068dfbb27e23ce3880e255d059cdff"""

r = subprocess.run(
    ["lark-cli", "im", "+messages-send", "--as", "bot",
     "--chat-id", "oc_8c4d4abac01cf27038af2a1a90e9a640",
     "--markdown", MSG],
    capture_output=True, text=True, timeout=180)
print("RC:", r.returncode)
print(r.stdout[-2500:])
print("ERR:", r.stderr[-1500:])
