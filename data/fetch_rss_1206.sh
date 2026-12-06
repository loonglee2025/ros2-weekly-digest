#!/bin/bash
# fetch rss / listing
D=/home/hermes/ros2-weekly-digest/data/2026-12-06
mkdir -p $D
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'

echo "=== direct latest.rss ==="
curl -sS -m 40 -A "$UA" -H 'Accept: application/rss+xml,application/xml' \
  -o $D/latest_rss.xml -w "http=%{http_code} size=%{size_download}\n" \
  https://discourse.openrobotics.org/latest.rss || echo "FAIL direct"

if [ ! -s $D/latest_rss.xml ] || [ "$(stat -c%s $D/latest_rss.xml)" -lt 2000 ]; then
  echo "=== fallback jina ==="
  curl -sS -m 60 -o $D/latest_rss_jina.md -w "http=%{http_code} size=%{size_download}\n" \
    https://r.jina.ai/https://discourse.openrobotics.org/latest.rss
fi

echo "=== projects page rss ==="
curl -sS -m 40 -A "$UA" -o $D/projects_rss.xml -w "http=%{http_code} size=%{size_download}\n" \
  https://discourse.openrobotics.org/c/projects/26.rss || echo "FAIL projects"

ls -la $D
