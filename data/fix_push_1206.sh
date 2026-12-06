#!/bin/bash
set -u
cd /home/hermes/ros2-weekly-digest || exit 1

echo "== working tree file?"; ls -l data/.tok_tmp 2>/dev/null || echo "absent"
echo "== branches/refs"; git branch -a

# purge the leaked file from local-only commits
FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch data/.tok_tmp' \
  --prune-empty -- 4b26c1e..HEAD 2>&1 | tail -8

echo "== verify gone"
git log --all --oneline -- data/.tok_tmp | head -3 || true
git rev-list --objects HEAD | grep -c 'data/.tok_tmp' || echo "0 refs in HEAD tree"

echo "== ignore file"
if ! grep -qx '.tok_tmp' .gitignore 2>/dev/null; then
  [ -f .gitignore ] || printf '' > .gitignore
  printf '\ndata/.tok_tmp\n*/.tok_tmp\n' >> .gitignore
fi
git add .gitignore reports/ data/
git -c user.name='LoongHermes' -c user.email='hermes@ultralytics.com' commit -m "chore: ignore local token scratch files" 2>&1 | tail -3

echo "== push"
AUTH=$(printf 'x-access-token:%s' "$(grep -o 'GITHUB_TOKEN=[A-Za-z0-9_]*' "$HOME/.hermes/.env" | head -1 | cut -d= -f2)" | base64 -w0)
GIT_TERMINAL_PROMPT=0 git -c http.extraheader="Authorization: Basic $AUTH" push origin main 2>&1 | tail -12
echo "== after"
git rev-list --left-right --count origin/main...main
git log --oneline -3
