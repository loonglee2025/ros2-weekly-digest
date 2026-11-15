Title: PLEM drive layer v0.11.0: EtherCAT CiA 402 drives under ros2_control on Jetson AGX Orin (Jazzy) - Projects - Open Robotics Discourse

URL Source: https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740

Published Time: 2026-11-12T21:24:39+00:00

Markdown Content:
- [x] 
*   [Open Source Robotics Foundation](https://openrobotics.org/)
*   [ROS](https://ros.org/)
    *   [Project homepage](https://ros.org/)
    *   [Documentation](https://docs.ros.org/)
    *   [Getting help and support](https://docs.ros.org/en/jazzy/Contact.html#support)
    *   [ROS Packages Index](https://index.ros.org/)
    *   [Media and trademarks](https://www.ros.org/blog/media)

*   [ros-controls](https://control.ros.org/)
    *   [Project homepage](https://control.ros.org/)
    *   [Documentation](https://control.ros.org/)

*   [Gazebo](https://gazebosim.org/)
    *   [Project homepage](https://gazebosim.org/)
    *   [Documentation](https://gazebosim.org/docs/latest/)
    *   [Fuel models database](https://app.gazebosim.org/dashboard)

*   [Open-RMF](https://open-rmf.org/)
    *   [Project homepage](https://open-rmf.org/)
    *   [Documentation](https://osrf.github.io/ros2multirobotbook/)

*   [Infrastructure](https://infrastructure.openrobotics.org/)
*   [Community](https://openrobotics.zulipchat.com/)
    *   [Chat Server](https://openrobotics.zulipchat.com/)
    *   [Submit a related event](https://docs.google.com/forms/d/e/1FAIpQLSdIhzm7-DnAlBIUSsU6lITnV6SHpl1Oo8otnhUKp3pUqUAhSA/viewform?usp=dialog)
    *   [Official events calendar](https://calendar.google.com/calendar/embed?src=agf3kajirket8khktupm9go748%40group.calendar.google.com)
    *   [Community events calendar](https://calendar.google.com/calendar/embed?src=c_3fc5c4d6ece9d80d49f136c1dcd54d7f44e1acefdbe87228c92ff268e85e2ea0%40group.calendar.google.com)

*   [Service Status](https://status.openrobotics.org/)

[Skip to main content](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740#main-container)

[![Image 1: Open Robotics Discourse](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/7/b/7b98914132076b3a570a1e6d77ebf9e752704b7b.svg)](https://discourse.openrobotics.org/)

Sign Up Log In
*    ​ 

*   [Topics](https://discourse.openrobotics.org/latest "All topics")
*    More 

 Categories 

*   [![Image 2: ros](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/2/6/26123a37f7aac0c6c95da44564ca0d81836a8628.png?v=16) ROS General](https://discourse.openrobotics.org/c/ros/ros-general/8)
*   [![Image 3: hammer](https://emoji.discourse-cdn.com/noto/hammer.png?v=16) Projects](https://discourse.openrobotics.org/c/projects/10)
*   [![Image 4: person_in_suit_levitating](https://emoji.discourse-cdn.com/noto/person_in_suit_levitating.png?v=16) Jobs](https://discourse.openrobotics.org/c/jobs/15)
*   [Site Feedback](https://discourse.openrobotics.org/c/site-feedback/3)
*   [All categories](https://discourse.openrobotics.org/categories)

 Tags 

*   [gazebo](https://discourse.openrobotics.org/tag/gazebo/67)
*   [infrastructure](https://discourse.openrobotics.org/tag/infrastructure/379)
*   [open-rmf](https://discourse.openrobotics.org/tag/open-rmf/346)
*   [ros](https://discourse.openrobotics.org/tag/ros/118)
*   [All tags](https://discourse.openrobotics.org/tags)

 ​ 

 ​ 

Open Robotics has a survey asking for _your_ feedback. Fill it in to enter a prize draw!

[Open Robotics](https://www.openrobotics.org/) works to support the development, distribution, and adoption of open-source software for use in robotics research, education, and product development. As an organisation and as a movement, we know a lot about the software, tools and standards that we build, but _we do not know enough about the people who use them_ in their work, in their hobbies, and in their studies.

What motivates people to use the Open Robotics Suite (ROS, ros-controls, Space ROS, Gazebo, Open-RMF, and the infrastructure that supports them), in whole or in part? What motivates companies to make their products depend on our software? What features are actually relied upon every day, and which are no longer necessary? Or, conversely, what motivates someone to _not_ use the Open Robotics Suite? To begin answering these questions, we are starting a new annual survey of everyone who is or could be using our software.

We are asking anyone and everyone who is in robotics, in any way, to answer this survey. Even if you do not use any Open Robotics software, or you think that ROS is not suitable for your work, or you’ve only just started learning Gazebo, or you tried and have abandoned ROS, we still want to hear from you. If you’ve never used ROS, Gazebo, or any of our other software, we want to hear from you!

Achieving our mission requires knowing who we are or should be building software for, no matter who they are or where they use it. This survey is how we get to know our community better.

**You can fill in the survey by following this link**: [https://go.openrobotics.org/orsurvey26](https://go.openrobotics.org/orsurvey26)

### [](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740#p-118556-prize-draw-1)Prize draw

All survey participants will have the opportunity to enter a prize draw to win one item of their choice from the [Open Robotics Store](https://store.openrobotics.org/). At the end of the survey you will have the opportunity to enter your email address for the purposes of entering this prize draw. You must enter a valid email address to be eligible for the prize draw. **50 participants will be chosen at random** from those who enter.

### [](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740#p-118556-deadline-2)Deadline

**The survey period ends on the 30th of November, 2026**. All _completed_ surveys received by this date will be eligible for the prize draw.

### [](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740#p-118556-who-should-fill-in-the-survey-3)Who should fill in the survey?

_Everyone_! We want the opinions of everyone working in, studying in, and playing in robotics. We want the opinions of every individual - not just one response per company. Get your colleagues to fill it in, your team mates, your staff, your classmates. The more information we have, the better we can work to ensure that the software you depend on better meets your needs - or, if you don’t use it, gets to the point where you want to!

# [PLEM drive layer v0.11.0: EtherCAT CiA 402 drives under ros2_control on Jetson AGX Orin (Jazzy)](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)

[![Image 5: hammer](https://emoji.discourse-cdn.com/noto/hammer.png?v=16)Projects](https://discourse.openrobotics.org/c/projects/10)

*   [ros2](https://discourse.openrobotics.org/tag/ros2/12),
*   [release](https://discourse.openrobotics.org/tag/release/8),
*   [jazzy](https://discourse.openrobotics.org/tag/jazzy/418)

You have selected **0** posts.

[select all](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)

[cancel selecting](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740)

## post by Woojin_Jun 3 days ago

[![Image 6](https://sea2.discourse-cdn.com/flex022/user_avatar/discourse.openrobotics.org/woojin_jun/48/36511_2.png)](https://discourse.openrobotics.org/u/woojin_jun)

[Woojin_Jun](https://discourse.openrobotics.org/u/woojin_jun)

[3d](https://discourse.openrobotics.org/t/plem-drive-layer-v0-11-0-ethercat-cia-402-drives-under-ros2-control-on-jetson-agx-orin-jazzy/59740 "Post date")

We have released the drive layer of PLEM as open source (Apache-2.0): [GitHub - WIM-Corporation/PLEM: Run EtherCAT servo drives from an NVIDIA Jetson: one YAML file per bus, a real-time loop under ros2_control, and a Python client. The open drive layer of PLEM by WIM. · GitHub](https://github.com/WIM-Corporation/PLEM)

It runs CiA 402 servo drives over EtherCAT from a Jetson AGX Orin (JetPack 7.2.1, PREEMPT_RT, IgH master 1.6.13, ROS 2 Jazzy). One YAML file describes a bus; `plem drive check` validates it before any drive moves, and `plem drive run` runs it under ros2_control in a real-time loop. Axes take FollowJointTrajectory or a command stream, and there is a small Python client.

*   csp, csv and cst per axis, up to eight axes on a bus
*   a bench step that records an approval in the file, protective stops on command gaps and limits
*   a setup wizard for the RT kernel, CPU isolation and the IgH master
*   on an Intel I210 at 1 kHz: three five-minute runs, zero overruns

One thing we hit on Jetson: with the default nvpps PTP-TSC lock on, EtherCAT distributed-clock deviation reached 328 µs; with it off, 3.5 µs. The wizard handles it, and the write-up is here: [Why Our EtherCAT Sync Fell Apart Every 110 Seconds: One Jetson Default, 328 µs to 3.5 µs | WIM Tech Blog](https://www.wimcorp.co.kr/tech/en/posts/embedded/jetson-nvpps-ethercat-dc-drift/)

The worked example is a pair of Panasonic A6B drives. If you run another CiA 402 drive, please open a “drive support” issue; that is how we pick the next one.

  

 ​ 

 ​ 

*   [ROS News for the Week of November 9th, 2026](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-november-9th-2026/59767)

37 views 2 links 

Reply

  

### Related topics

Topic list, column headers with buttons are sortable.
| Topic | Replies | Views | Activity |
| --- | --- | --- | --- |
| [EtherCAT compatible module driver for ros2_control](https://discourse.openrobotics.org/t/ethercat-compatible-module-driver-for-ros2-control/25616) [Drivers](https://discourse.openrobotics.org/c/archive/drivers/54) * [ros2](https://discourse.openrobotics.org/tag/ros2/12), * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300), * [drivers](https://discourse.openrobotics.org/tag/drivers/123) | [2](https://discourse.openrobotics.org/t/ethercat-compatible-module-driver-for-ros2-control/25616/1) | 8.2k | [Jan 2023](https://discourse.openrobotics.org/t/ethercat-compatible-module-driver-for-ros2-control/25616/3) |
| [Gatorcat: EtherCAT on Zenoh / ROS](https://discourse.openrobotics.org/t/gatorcat-ethercat-on-zenoh-ros/43050) [![Image 7: ros](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/2/6/26123a37f7aac0c6c95da44564ca0d81836a8628.png?v=16)ROS General](https://discourse.openrobotics.org/c/ros/ros-general/8) * [ros2](https://discourse.openrobotics.org/tag/ros2/12) | [0](https://discourse.openrobotics.org/t/gatorcat-ethercat-on-zenoh-ros/43050/1) | 333 | [Apr 2025](https://discourse.openrobotics.org/t/gatorcat-ethercat-on-zenoh-ros/43050/1) |
| [New PCA9685 driver for ROS](https://discourse.openrobotics.org/t/new-pca9685-driver-for-ros/8299) [![Image 8: hammer](https://emoji.discourse-cdn.com/noto/hammer.png?v=16)Projects](https://discourse.openrobotics.org/c/projects/10) | [25](https://discourse.openrobotics.org/t/new-pca9685-driver-for-ros/8299/1) | 10.1k | [Jan 2022](https://discourse.openrobotics.org/t/new-pca9685-driver-for-ros/8299/27) |
| [ROS 2 driver for Mitsubishi Melfa RV-FR](https://discourse.openrobotics.org/t/ros-2-driver-for-mitsubishi-melfa-rv-fr/39340) [Drivers](https://discourse.openrobotics.org/c/archive/drivers/54) | [15](https://discourse.openrobotics.org/t/ros-2-driver-for-mitsubishi-melfa-rv-fr/39340/1) | 3.9k | [Oct 2024](https://discourse.openrobotics.org/t/ros-2-driver-for-mitsubishi-melfa-rv-fr/39340/16) |
| [Gazebo ros2 controller, cannot moving drone](https://discourse.openrobotics.org/t/gazebo-ros2-controller-cannot-moving-drone/48567) [Gazebo Help](https://discourse.openrobotics.org/c/archive/gazebo-help/124) * [ros2](https://discourse.openrobotics.org/tag/ros2/12), * [gazebo](https://discourse.openrobotics.org/tag/gazebo/67) | [4](https://discourse.openrobotics.org/t/gazebo-ros2-controller-cannot-moving-drone/48567/1) | 890 | [Sep 2024](https://discourse.openrobotics.org/t/gazebo-ros2-controller-cannot-moving-drone/48567/5) |
