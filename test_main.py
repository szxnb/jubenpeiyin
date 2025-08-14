"""
测试版本的主应用 - 不需要数据库连接
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os

# 创建FastAPI应用
app = FastAPI(
    title="剧本配音助手",
    version="1.0.0",
    description="AI驱动的剧本配音工具，支持自动台词提取、情绪分析和语音合成"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用剧本配音助手",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running",
        "features": [
            "智能剧本解析",
            "角色识别",
            "情绪分析",
            "语音合成"
        ]
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "app_name": "剧本配音助手",
        "version": "1.0.0",
        "env_check": {
            "deepseek_key": "已配置" if os.getenv("DEEPSEEK_API_KEY") else "未配置",
            "hailuo_key": "已配置" if os.getenv("HAILUO_API_KEY") else "未配置"
        }
    }

@app.get("/api/upload/supported-formats")
async def get_supported_formats():
    """获取支持的文件格式"""
    return {
        "supported_formats": [
            {
                "extension": ".docx",
                "description": "Microsoft Word 文档 (2007+)"
            },
            {
                "extension": ".doc", 
                "description": "Microsoft Word 文档 (97-2003)"
            }
        ],
        "max_file_size": "50MB",
        "notes": [
            "请确保剧本格式规范，角色名称使用冒号分隔",
            "支持中文和英文角色名称",
            "舞台指示请使用括号标注"
        ]
    }

@app.get("/demo/script-structure")
async def demo_script_structure():
    """演示剧本结构解析"""
    return {
        "example_script": """第一场

张三：你好，李四！今天天气真不错啊！（开心地打招呼）
李四：是啊，阳光明媚的。我们去公园走走吧？
张三：好主意！我正好想出去透透气。（兴奋地回答）""",
        "parsed_result": {
            "characters": ["张三", "李四"],
            "scenes": ["第一场"],
            "dialogues": [
                {
                    "character": "张三",
                    "text": "你好，李四！今天天气真不错啊！",
                    "scene": "第一场",
                    "stage_direction": "开心地打招呼",
                    "predicted_emotion": "开心"
                },
                {
                    "character": "李四", 
                    "text": "是啊，阳光明媚的。我们去公园走走吧？",
                    "scene": "第一场",
                    "predicted_emotion": "平静"
                },
                {
                    "character": "张三",
                    "text": "好主意！我正好想出去透透气。",
                    "scene": "第一场", 
                    "stage_direction": "兴奋地回答",
                    "predicted_emotion": "兴奋"
                }
            ]
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("test_main:app", host="0.0.0.0", port=8000, reload=True)
