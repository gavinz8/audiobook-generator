#!/bin/bash
# GitHub 推送脚本
# 使用方法: ./push-to-github.sh <你的GitHub Token>

if [ -z "$1" ]; then
    echo "使用方法: ./push-to-github.sh <你的GitHub Token>"
    echo ""
    echo "如何获取 GitHub Token:"
    echo "1. 访问 https://github.com/settings/tokens"
    echo "2. 点击 'Generate new token (classic)'"
    echo "3. 选择 'repo' 权限"
    echo "4. 生成后复制 token"
    exit 1
fi

TOKEN=$1
REPO_URL="https://${TOKEN}@github.com/gavinz8/audiobook-generator.git"

echo "正在推送到 GitHub..."
git remote set-url origin "$REPO_URL"
git push -u origin master

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo "仓库地址: https://github.com/gavinz8/audiobook-generator"
else
    echo ""
    echo "❌ 推送失败，请检查 token 是否正确"
fi

# 重置远程 URL（移除 token）
git remote set-url origin https://github.com/gavinz8/audiobook-generator.git
