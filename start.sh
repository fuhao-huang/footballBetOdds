#!/bin/bash

echo "🚀 启动足球博彩赔率对比系统..."

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    echo "📋 安装依赖包..."
    source venv/bin/activate
    pip install fastapi uvicorn
else
    echo "✅ 虚拟环境已存在"
fi

# 激活虚拟环境并启动应用
echo "🔧 激活虚拟环境..."
source venv/bin/activate

echo "🌐 启动Web服务..."
echo "📊 访问地址: http://localhost:8000"
echo "📖 API文档: http://localhost:8000/docs"
echo "🛑 按 Ctrl+C 停止服务"
echo ""

# 启动应用
python test_app.py