#!/usr/bin/env bash
# 通过 GitHub Contents API 上传文件（当 git HTTPS 传输被网络阻断时使用）
set -u
export PATH="$PATH:/c/Program Files/Git Hub CLI"
REPO="wdf7777/ai-learning-journey"
BRANCH="main"
cd "$(dirname "$0")"

upload() {
  local path="$1"
  local b64
  b64=$(base64 "$path" | tr -d '\n\r')
  printf '上传 %s ... ' "$path"
  if gh api -X PUT "repos/$REPO/contents/$path" \
      -f message="add $path" \
      -f content="$b64" \
      -f branch="$BRANCH" >/dev/null 2>&1; then
    echo "OK"
  else
    echo "失败"
  fi
}

upload ".gitignore"
upload "requirements.txt"
upload "setup_github.sh"
upload "stage1_python/01_data_check.py"
upload "stage1_python/sales.csv"
upload "stage1_python/sales_by_city.png"
echo "上传完成"
