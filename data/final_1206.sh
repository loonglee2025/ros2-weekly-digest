#!/bin/bash
set -u
cd /home/hermes/ros2-weekly-digest || exit 1
rm -f reports/_payload_1206.md
git add data/ reports/ .gitignore
git -c user.name='LoongHermes' -c user.email='hermes@ultralytics.com' commit -m "data: add 2026-12-06 archive scripts (fetch, status, push, lark doc, message)" 2>&1 | tail -3
AUTH=$(printf 'x-access-token:%s' "$(grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' "$HOME/.hermes/.env" | head -1 | cut -d= -f2)" | base64 -w0)
GIT_TERMINAL_PROMPT=0 git -c http.extraheader="Authorization: Basic $AUTH" push origin main 2>&1 | tail -4
echo "--- sync state"
git rev-list --left-right --count origin/main...main
git log --oneline -2
ls reports/ | tail -3
