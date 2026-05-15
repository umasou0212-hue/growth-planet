#!/bin/bash
# 成长星球部署脚本

echo "🌟 开始部署成长星球..."

# 安装 Python3 和 pip（如果没有）
if ! command -v python3 &> /dev/null; then
    echo "安装 Python3..."
    apt-get update && apt-get install -y python3 python3-pip
fi

# 安装依赖
echo "📦 安装依赖..."
pip3 install -r requirements.txt

# 启动应用（前台运行，用于测试）
echo "🚀 启动应用..."
echo "访问地址: http://你的服务器IP:8501"
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
