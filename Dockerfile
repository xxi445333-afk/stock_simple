FROM python:3.11-slim

WORKDIR /app

# 安装依赖
RUN pip install yfinance pandas

# 复制脚本
COPY stock_analysis.py .

# 创建报告目录
RUN mkdir -p reports

# 设置命令
CMD ["python", "stock_analysis.py"]
