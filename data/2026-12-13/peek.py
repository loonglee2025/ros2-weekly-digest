import urllib.request, ssl, re
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
h = urllib.request.urlopen('https://repo.ros2.org/status_page/ros_lyrical_default.html', timeout=40, context=ctx).read().decode('utf-8','replace')
print(len(h))
i = h.find('<tr')
print(h[i:i+2500])
