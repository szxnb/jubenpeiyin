#!/bin/bash

# 剧本配音助手 - 启动脚本

echo "🎭 剧本配音助手 - 启动中..."

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "❌ Docker未安装，请先安装Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose未安装，请先安装Docker Compose"
    exit 1
fi

# 检查环境变量文件
if [ ! -f .env ]; then
    echo "⚠️  未找到.env文件，从模板创建..."
    cp env_example .env
    echo "📝 请编辑.env文件，填写API密钥等配置信息"
    echo "   特别是 DEEPSEEK_API_KEY 和 HAILUO_API_KEY"
    read -p "是否现在编辑.env文件？(y/n): " edit_env
    if [ "$edit_env" = "y" ]; then
        ${EDITOR:-nano} .env
    fi
fi

# 创建必要的目录
echo "📁 创建必要的目录..."
mkdir -p uploads audio_output

# 检查端口是否被占用
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null; then
    echo "⚠️  端口8000已被占用，请先关闭占用的程序"
    echo "   或者修改docker-compose.yml中的端口配置"
    exit 1
fi

# 启动服务
echo "🚀 启动Docker服务..."
docker-compose up -d

# 等待服务启动
echo "⏳ 等待服务启动完成..."
sleep 10

# 检查服务状态
echo "🔍 检查服务状态..."
docker-compose ps

# 健康检查
echo "🏥 进行健康检查..."
if curl -f http://localhost:8000/health >/dev/null 2>&1; then
    echo "✅ 服务启动成功！"
    echo ""
    echo "🌐 访问地址:"
    echo "   主页: http://localhost:8000"
    echo "   API文档: http://localhost:8000/docs"
    echo "   健康检查: http://localhost:8000/health"
    echo ""
    echo "📊 查看日志:"
    echo "   docker-compose logs -f web"
    echo ""
    echo "⏹️  停止服务:"
    echo "   docker-compose down"
else
    echo "❌ 服务启动失败，请检查日志:"
    echo "   docker-compose logs web"
fi
