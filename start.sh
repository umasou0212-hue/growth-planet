#!/bin/bash
# 后台运行成长星球

echo "🌟 启动成长星球（后台运行）..."

# 停止旧进程
pkill -f "streamlit run app.py"

# 后台启动
nohup streamlit run app.py --server.port 8501 --server.address 0.0.0.0 > app.log 2>&1 &

echo "✅ 应用已在后台启动"
echo "📝 日志文件: app.log"
echo "🌐 访问地址: http://你的服务器IP:8501"
echo ""
echo "查看日志: tail -f app.log"
echo "停止应用: pkill -f 'streamlit run app.py'"
