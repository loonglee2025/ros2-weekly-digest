#!/bin/bash
# resolve token, commit and push without leaking credentials
set -u
cd /home/hermes/ros2-weekly-digest || exit 1
TOKEN=""
if [ -f "$HOME/.hermes/.env" ]; then
  TOKEN=$(grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' "$HOME/.hermes/.env" | head -1 | cut -d= -f2)
fi
if [ -z "$TOKEN" ] && [ -f "$HOME/.zshrc" ]; then
  TOKEN=$(grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' "$HOME/.zshrc" | head -1 | cut -d= -f2)
fi
echo "token_len=${#TOKEN}"

git add reports/ data/ 2>&1 | tail -2
git -c user.name='LoongHermes' -c user.email='hermes@ultralytics.com' \
  commit -m "weekly: add ROS2 digest for 2026-12-06" 2>&1 | tail -5

if [ -n "$TOKEN" ]; then
  AUTH=$(printf 'x-access-token:%s' "$TOKEN" | base64 -w0)
  GIT_TERMINAL_PROMPT=0 git -c http.extraheader="Authorization: Basic $AUTH" push origin main 2>&1 | tail -6
else
  GIT_TERMINAL_PROMPT=0 git push origin main 2>&1 | tail -6
fi
echo "exit=$?"
git log --oneline -2
