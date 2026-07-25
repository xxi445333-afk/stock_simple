#!/bin/bash

echo "🚀 运行股票分析"
echo "=============="

# 构建 Docker 镜像
echo "📦 构建 Docker 镜像..."
docker build -t stock-analysis-simple .

echo ""
echo "📊 运行分析..."
docker run --rm -v $(pwd)/reports:/app/reports stock-analysis-simple

echo ""
echo "📁 查看报告:"
ls -la reports/
