#!/bin/bash

echo "🌐 启动股票分析 Web 服务器"
echo "========================"

# 构建 Web 镜像
echo "📦 构建 Web 镜像..."
docker build -f Dockerfile.web -t stock-analysis-web .

echo ""
echo "🚀 启动 Web 服务器..."
echo "访问地址: http://localhost:5000"
echo ""

docker run --rm -p 5000:5000 -v $(pwd)/reports:/app/reports stock-analysis-web
