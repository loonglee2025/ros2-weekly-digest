Title: String command and state interfaces in ros2_control - ros-controls / ros-controls General - Open Robotics Discourse

URL Source: https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304

Published Time: 2026-10-29T02:49:38+00:00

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

[Skip to main content](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304#main-container)

[![Image 2: Open Robotics Discourse](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/7/b/7b98914132076b3a570a1e6d77ebf9e752704b7b.svg)](https://discourse.openrobotics.org/)

Sign Up Log In
*    ​ 

*   [Topics](https://discourse.openrobotics.org/latest "All topics")
*    More 

 Categories 

*   [![Image 3: ros](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/2/6/26123a37f7aac0c6c95da44564ca0d81836a8628.png?v=16) ROS General](https://discourse.openrobotics.org/c/ros/ros-general/8)
*   [![Image 4: hammer](https://emoji.discourse-cdn.com/noto/hammer.png?v=16) Projects](https://discourse.openrobotics.org/c/projects/10)
*   [![Image 5: person_in_suit_levitating](https://emoji.discourse-cdn.com/noto/person_in_suit_levitating.png?v=16) Jobs](https://discourse.openrobotics.org/c/jobs/15)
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

### [](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304#p-118556-prize-draw-1)Prize draw

All survey participants will have the opportunity to enter a prize draw to win one item of their choice from the [Open Robotics Store](https://store.openrobotics.org/). At the end of the survey you will have the opportunity to enter your email address for the purposes of entering this prize draw. You must enter a valid email address to be eligible for the prize draw. **50 participants will be chosen at random** from those who enter.

### [](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304#p-118556-deadline-2)Deadline

**The survey period ends on the 30th of November, 2026**. All _completed_ surveys received by this date will be eligible for the prize draw.

### [](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304#p-118556-who-should-fill-in-the-survey-3)Who should fill in the survey?

_Everyone_! We want the opinions of everyone working in, studying in, and playing in robotics. We want the opinions of every individual - not just one response per company. Get your colleagues to fill it in, your team mates, your staff, your classmates. The more information we have, the better we can work to ensure that the software you depend on better meets your needs - or, if you don’t use it, gets to the point where you want to!

# [String command and state interfaces in ros2_control](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304)

[![Image 6: ros-controls](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/b/d/bd001b435bdafbfd264f8651019edc51e1d61413.png?v=16)ros-controls](https://discourse.openrobotics.org/c/ros-controls/106)[![Image 7: speech_balloon](https://emoji.discourse-cdn.com/noto/speech_balloon.png?v=16)ros-controls General](https://discourse.openrobotics.org/c/ros-controls/ros-controls-general/108)

You have selected **0** posts.

[select all](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304)

[cancel selecting](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304)

## post by nnarain 4 days ago

[![Image 8](https://sea2.discourse-cdn.com/flex022/user_avatar/discourse.openrobotics.org/nnarain/48/10394_2.png)](https://discourse.openrobotics.org/u/nnarain)

[nnarain](https://discourse.openrobotics.org/u/nnarain)

[4d](https://discourse.openrobotics.org/t/string-command-and-state-interfaces-in-ros2-control/59304 "Post date")

Hello ros control friends.

I have a issue here that I was looking to get opinions on: [strings for command and state interfaces · Issue #3491 · ros-controls/ros2_control · GitHub](https://github.com/ros-controls/ros2_control/issues/3491)

Basically it is very common for us to have to read strings from the hardware devices that we support. Software/firmware versions are a big one. Checksums for interlocking, diagnostics and metrics, etc.

I think using `control_msgs/msgs/GenericHardwareStatus` helps in some use cases. But I do feel there are some cases where we’d want the get a string from a device and map it into an existing message (like the battery state serial number).

And in one case over the years at least, we needed to send commands to hardware using formatted strings.

Now the implication of this is real time aspect of ros2_control. Though I feel there are lots of case for our application that isn’t “real time” per se. It just that the data follows the same pathway as everything else and it makes the most sense that it be natively supported in ros2_control.

I’m curious if anyone else has this use case and if there are any existing solution people have come up with.

  

![Image 9: heart](https://emoji.discourse-cdn.com/noto/heart.png?v=16) 1 

 ​ 

 ​ 

*   [ROS News for the Week of October 26th, 2026 ![Image 10: jack_o_lantern](https://emoji.discourse-cdn.com/noto/jack_o_lantern.png?v=16)](https://discourse.openrobotics.org/t/ros-news-for-the-week-of-october-26th-2026/59367)

54 views 1 link 

Reply

  

### Related topics

Topic list, column headers with buttons are sortable.
| Topic | Replies | Views | Activity |
| --- | --- | --- | --- |
| [Best practices for accessing non-controls information alongside ros2_control](https://discourse.openrobotics.org/t/best-practices-for-accessing-non-controls-information-alongside-ros2-control/38721) [Drivers](https://discourse.openrobotics.org/c/archive/drivers/54) * [ros2](https://discourse.openrobotics.org/tag/ros2/12), * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300) | [4](https://discourse.openrobotics.org/t/best-practices-for-accessing-non-controls-information-alongside-ros2-control/38721/1) | 546 | [Jul 2024](https://discourse.openrobotics.org/t/best-practices-for-accessing-non-controls-information-alongside-ros2-control/38721/6) |
| [Proposal: Standardized Hardware Status Reporting in ros2_control](https://discourse.openrobotics.org/t/proposal-standardized-hardware-status-reporting-in-ros2-control/49461) [![Image 11: speech_balloon](https://emoji.discourse-cdn.com/noto/speech_balloon.png?v=16)ros-controls General](https://discourse.openrobotics.org/c/ros-controls/ros-controls-general/108) * [ros2](https://discourse.openrobotics.org/tag/ros2/12), * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300), * [hardware](https://discourse.openrobotics.org/tag/hardware/125), * [gsoc](https://discourse.openrobotics.org/tag/gsoc/60), * [discussion](https://discourse.openrobotics.org/tag/discussion/93) | [1](https://discourse.openrobotics.org/t/proposal-standardized-hardware-status-reporting-in-ros2-control/49461/1) | 401 | [Aug 2025](https://discourse.openrobotics.org/t/proposal-standardized-hardware-status-reporting-in-ros2-control/49461/2) |
| [Looking for feedback on design on ROS2 control interface for Robotiq 3F Gripper!](https://discourse.openrobotics.org/t/looking-for-feedback-on-design-on-ros2-control-interface-for-robotiq-3f-gripper/35122) [![Image 12: hammer](https://emoji.discourse-cdn.com/noto/hammer.png?v=16)Projects](https://discourse.openrobotics.org/c/projects/10) * [ros2](https://discourse.openrobotics.org/tag/ros2/12), * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300), * [robotiq](https://discourse.openrobotics.org/tag/robotiq/392) | [7](https://discourse.openrobotics.org/t/looking-for-feedback-on-design-on-ros2-control-interface-for-robotiq-3f-gripper/35122/1) | 3.3k | [Jan 2024](https://discourse.openrobotics.org/t/looking-for-feedback-on-design-on-ros2-control-interface-for-robotiq-3f-gripper/35122/8) |
| [Upcoming breaking changes in ros2_control: deprecated Handle / export APIs removed](https://discourse.openrobotics.org/t/upcoming-breaking-changes-in-ros2-control-deprecated-handle-export-apis-removed/58708) [![Image 13: ros](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/2/6/26123a37f7aac0c6c95da44564ca0d81836a8628.png?v=16)ROS General](https://discourse.openrobotics.org/c/ros/ros-general/8) * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300), * [ros-controls](https://discourse.openrobotics.org/tag/ros-controls/600) | [0](https://discourse.openrobotics.org/t/upcoming-breaking-changes-in-ros2-control-deprecated-handle-export-apis-removed/58708/1) | 258 | [24d](https://discourse.openrobotics.org/t/upcoming-breaking-changes-in-ros2-control-deprecated-handle-export-apis-removed/58708/1) |
| [Ros2_control read/write handles](https://discourse.openrobotics.org/t/ros2-control-read-write-handles/30634) [![Image 14: ros](https://us1.discourse-cdn.com/flex022/uploads/ros/original/3X/2/6/26123a37f7aac0c6c95da44564ca0d81836a8628.png?v=16)ROS General](https://discourse.openrobotics.org/c/ros/ros-general/8) * [ros2_control](https://discourse.openrobotics.org/tag/ros2-control/300) | [5](https://discourse.openrobotics.org/t/ros2-control-read-write-handles/30634/1) | 869 | [Apr 2023](https://discourse.openrobotics.org/t/ros2-control-read-write-handles/30634/6) |
