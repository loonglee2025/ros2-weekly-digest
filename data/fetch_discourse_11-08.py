#!/usr/bin/env python3
import os, subprocess, time

OUT = os.path.expanduser("~/ros2-weekly-digest/data/2026-11-08")
os.makedirs(OUT, exist_ok=True)

TOPICS = [
    ("pmc_1103", "https://discourse.ros.org/t/ros-pmc-minutes-for-november-03-2026/59490"),
    ("gazebo_pmc_1102", "https://discourse.ros.org/t/gazebo-pmc-meeting-minutes-2026-11-02/59501"),
    ("rosnews_1102", "https://discourse.ros.org/t/ros-news-for-the-week-of-november-2nd-2026/59601"),
    ("zed_buffer", "https://discourse.ros.org/t/zed-ros-2-wrapper-5-6-cuda-zero-copy-with-rosidl-buffer-for-ros-2-lyrical-and-isaac-ros-5/59608"),
    ("topic_stats_removal", "https://discourse.ros.org/t/topic-statistics-and-libstatistics-collector-removed-from-rclcpp-in-rolling-makoa-mata-mata/59481"),
    ("bazel_registry", "https://discourse.ros.org/t/build-ros-2-lyrical-with-bazel-new-ros-central-registry-release-and-a-call-for-a-working-group/59532"),
    ("ai_slop", "https://discourse.ros.org/t/ai-agents-ai-tools-ai-slop-on-open-robotics-discourse-and-elsewhere/59530"),
    ("gazebo_macos_eos", "https://discourse.ros.org/t/early-end-of-support-of-gazebo-harmonic-fortress-on-macos/59605"),
    ("ros2control_lyrical", "https://discourse.ros.org/t/ros2-control-in-lyrical-luth-whats-new/59593"),
    ("interop_sig", "https://discourse.ros.org/t/interop-sig-05-november-2026-capability-declarations/59512"),
    ("mabel", "https://discourse.ros.org/t/mabel-an-open-source-56-dof-bimanual-mobile-robot-from-nyu-and-the-university-of-toronto/59597"),
    ("manyforge", "https://discourse.openrobotics.org/t/manyforge-a-new-manipulation-framework/59559"),
]

for name, url in TOPICS:
    dst = os.path.join(OUT, name + ".md")
    if os.path.exists(dst) and os.path.getsize(dst) > 3000:
        print(f"skip {name}")
        continue
    proxied = "https://r.jina.ai/" + url
    r = subprocess.run(["curl", "-s", "-m", "90", proxied, "-o", dst],
                       capture_output=True, text=True)
    size = os.path.getsize(dst) if os.path.exists(dst) else 0
    print(f"{name}: {size} bytes rc={r.returncode}")
    time.sleep(3)
