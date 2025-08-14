# 剧本配音助手 🎭🎙️

一款基于AI技术的智能剧本配音工具，支持自动台词提取、情绪分析和语音合成。

## ✨ 主要功能

- 📄 **智能剧本解析**: 自动从Word文档中提取台词和角色信息
- 🎭 **角色识别**: 智能识别剧本中的角色和对话结构
- 😊 **情绪分析**: 基于DeepSeek AI分析台词情绪（开心、愤怒、悲伤等）
- 🎙️ **语音合成**: 使用海螺AI生成高质量的角色配音
- 🎵 **批量处理**: 支持整个剧本的批量配音生成
- 📊 **项目管理**: 完整的项目管理和进度跟踪

## 🚀 快速开始

### 环境要求

- Docker & Docker Compose
- Python 3.9+ (如果本地开发)
- PostgreSQL 13+
- Redis 6+

### 1. 克隆项目

```bash
git clone <repository-url>
cd jubenpeiyin
```

### 2. 配置环境变量

复制环境变量模板并填写API密钥：

```bash
cp env_example .env
```

编辑 `.env` 文件，填写以下必要信息：

```env
# DeepSeek API配置
DEEPSEEK_API_KEY=your-deepseek-api-key

# 海螺AI配置  
HAILUO_API_KEY=your-hailuo-api-key
HAILUO_GROUP_ID=your-group-id

# 安全密钥
SECRET_KEY=your-secret-key-for-jwt
```

### 3. 使用Docker启动

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f web
```

### 4. 访问应用

- **API文档**: http://localhost:8000/docs
- **健康检查**: http://localhost:8000/health
- **主页**: http://localhost:8000

## 📋 API使用指南

### 用户认证

```bash
# 注册用户
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com", 
    "password": "password123"
  }'

# 用户登录
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=password123"
```

### 项目管理

```bash
# 创建项目
curl -X POST "http://localhost:8000/api/projects/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "我的剧本项目",
    "description": "这是一个测试项目"
  }'

# 上传剧本文件
curl -X POST "http://localhost:8000/api/upload/1/script" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@your_script.docx"
```

## 🏗️ 项目结构

```
jubenpeiyin/
├── app/                    # 主应用代码
│   ├── api/               # API路由
│   ├── core/              # 核心配置
│   ├── models/            # 数据库模型
│   ├── services/          # 业务逻辑服务
│   └── utils/             # 工具函数
├── uploads/               # 上传文件存储
├── audio_output/          # 生成的音频文件
├── tests/                 # 测试代码
├── frontend/              # 前端代码（计划中）
├── docker-compose.yml     # Docker编排文件
├── Dockerfile            # Docker镜像配置
├── requirements.txt      # Python依赖
└── README.md             # 项目说明
```

## 🔧 技术架构

### 后端技术栈

- **Web框架**: FastAPI
- **数据库**: PostgreSQL
- **缓存**: Redis  
- **任务队列**: Celery
- **AI服务**: DeepSeek (情绪分析) + 海螺AI (语音合成)

### 服务架构

```
用户请求 → Nginx → FastAPI → 业务服务
                    ↓
                数据库 + 缓存
                    ↓
              AI服务调用 (异步)
```

## 📝 剧本格式要求

为了获得最佳的解析效果，请确保您的Word剧本符合以下格式：

```
第一场

张三：你好，今天天气真不错！
李四：是啊，我们去公园走走吧。（高兴地说）
张三：好主意！（兴奋）

第二场

...
```

**格式说明**:
- 使用中文或英文冒号分隔角色名和台词
- 舞台指示使用括号标注
- 场景使用"第X场"或"Scene X"标记

## 🔍 API文档

启动应用后，访问 http://localhost:8000/docs 查看完整的API文档，包括：

- 用户认证和管理
- 项目CRUD操作
- 文件上传和处理
- 配音生成和下载

## 🛠️ 开发环境

### 本地开发

```bash
# 安装依赖
pip install -r requirements.txt

# 设置环境变量
export DATABASE_URL="postgresql://user:password@localhost:5432/scriptvoice"
export REDIS_URL="redis://localhost:6379"

# 启动开发服务器
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 运行测试

```bash
# 安装测试依赖
pip install pytest pytest-asyncio

# 运行测试
pytest tests/
```

## 📊 监控和日志

### 查看服务日志

```bash
# 查看所有服务日志
docker-compose logs

# 查看特定服务日志
docker-compose logs web
docker-compose logs celery
docker-compose logs db
```

### 健康检查

```bash
# 应用健康状态
curl http://localhost:8000/health

# 数据库连接测试
docker-compose exec db psql -U scriptvoice -d scriptvoice -c "SELECT 1;"
```

## 🚧 开发路线图

- [x] 基础后端API开发
- [x] 文档解析和台词提取
- [x] 情绪分析集成
- [x] 语音合成功能
- [x] Docker容器化部署
- [ ] Web前端界面
- [ ] 移动端应用
- [ ] 批量处理优化
- [ ] 更多语音选项
- [ ] 多语言支持

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🆘 常见问题

### Q: 上传文件失败怎么办？
A: 请检查文件格式是否为.docx或.doc，文件大小是否超过50MB限制。

### Q: 情绪分析不准确？
A: 可以在项目详情页面手动调整台词的情绪标注。

### Q: 配音质量不满意？
A: 可以在角色设置中调整语音参数，或选择不同的音色类型。

### Q: API调用限制？
A: 请检查DeepSeek和海螺AI的API配额和调用频率限制。

## 📧 联系我们

如有问题或建议，请通过以下方式联系：

- 提交 Issue: [GitHub Issues](repository-url/issues)
- 邮箱: your-email@example.com

---

**注意**: 请确保妥善保管您的API密钥，不要将其提交到公共代码库中。
