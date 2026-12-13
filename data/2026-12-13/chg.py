import urllib.request
for repo, tag in [('ros2/geometry2','0.47.0'), ('ros2/rclpy','11.1.0'), ('ros2/rclcpp','33.2.2'), ('ros2/rosbag2','0.36.0')]:
    url = f'https://raw.githubusercontent.com/{repo}/{tag}/CHANGELOG.rst'
    try:
        t = urllib.request.urlopen(url, timeout=30).read().decode('utf-8','replace')
    except Exception as e:
        print(repo, tag, 'ERR', e); continue
    print('='*10, repo, tag)
    print(t[:1500])
    print()
