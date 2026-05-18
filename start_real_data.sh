#!/bin/bash

echo "🚀 启动足球博彩赔率对比系统 - 真实数据版"
echo "=" * 60

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📋 检查依赖包..."
pip install -q fastapi uvicorn requests python-dotenv

# 检查API密钥
if [ -z "$FOOTBALL_API_KEY" ] && [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  未检测到API密钥配置"
    echo ""
    echo "选择一个选项:"
    echo "1) 配置真实API密钥 (推荐)"
    echo "2) 使用演示数据启动"
    echo ""
    read -p "请选择 (1/2): " choice

    if [ "$choice" = "1" ]; then
        echo "🔑 启动API密钥配置工具..."
        python setup_real_data.py
        echo ""
        echo "⏳ 请配置完成后重新运行此脚本"
        exit 0
    fi
fi

# 加载环境变量
if [ -f ".env" ]; then
    echo "📁 加载环境变量..."
    export $(cat .env | xargs)
fi

# 显示配置状态
if [ -n "$FOOTBALL_API_KEY" ]; then
    echo "✅ 真实API密钥已配置"
    echo "📊 将获取真实的足球赔率数据"
else
    echo "🎭 使用演示数据模式"
    echo "💡 配置API密钥获取真实数据: python setup_real_data.py"
fi

echo ""
echo "🌐 启动Web服务..."
echo "📊 访问地址: http://localhost:8000"
echo "📖 API文档: http://localhost:8000/docs"
echo "📋 系统状态: http://localhost:8000/api/v1/status"
echo "🔄 手动刷新: http://localhost:8000/api/v1/refresh-data"
echo "🛑 按 Ctrl+C 停止服务"
echo ""

# 启动应用
python real_data_app.py