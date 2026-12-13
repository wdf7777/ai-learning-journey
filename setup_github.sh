#!/usr/bin/env bash
# 首次把本地仓库推送到 GitHub：登录 -> 修正提交身份 -> 建仓库 -> 推送
# 运行方式：在仓库目录执行  bash setup_github.sh
set -e
export PATH="$PATH:/c/Program Files/Git Hub CLI"

cd "$(dirname "$0")"

echo "=== 1. 检查 GitHub 登录状态 ==="
if ! gh auth status >/dev/null 2>&1; then
  echo "尚未登录 GitHub，将打开浏览器授权，请按提示完成登录。"
  gh auth login --web --git-protocol https
fi
gh auth status

echo "=== 2. 用你的 GitHub 身份修正提交作者 ==="
LOGIN=$(gh api user --jq .login)
EMAIL=$(gh api user --jq .email)
if [ -z "$EMAIL" ]; then
  EMAIL="${LOGIN}@users.noreply.github.com"
fi
git config user.name "$LOGIN"
git config user.email "$EMAIL"
git commit --amend --reset-author --no-edit >/dev/null
echo "提交身份已修正为：$LOGIN <$EMAIL>"

echo "=== 3. 创建公开仓库并推送 ==="
gh repo create ai-learning-journey --public --source=. --remote=origin --push

echo "=== 4. 完成，打开仓库页面 ==="
gh repo view --web
