"""
剧本配音助手 - 主应用程序
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import uvicorn

from app.core.config import settings
from app.core.database import init_db
from app.api import api_router

# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI驱动的剧本配音工具，支持自动台词提取、情绪分析和语音合成",
    docs_url="/docs" if settings.debug else None,
    redoc_url="/redoc" if settings.debug else None
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.debug else settings.allowed_hosts,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册API路由
app.include_router(api_router, prefix="/api")

# 静态文件服务
app.mount("/uploads", StaticFiles(directory=settings.upload_path), name="uploads")
app.mount("/audio", StaticFiles(directory=settings.audio_output_path), name="audio")


@app.on_event("startup")
async def startup_event():
    """应用启动事件"""
    try:
        await init_db()
        print(f"✅ {settings.app_name} v{settings.app_version} 启动成功")
        print(f"📊 数据库连接: {settings.database_url.split('@')[-1] if '@' in settings.database_url else 'SQLite'}")
        print(f"🔧 调试模式: {'开启' if settings.debug else '关闭'}")
        print(f"🌐 API文档: http://localhost:8000/docs" if settings.debug else "")
    except Exception as e:
        print(f"❌ 应用启动失败: {str(e)}")
        raise


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭事件"""
    print(f"👋 {settings.app_name} 正在关闭...")


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": f"欢迎使用{settings.app_name}",
        "version": settings.app_version,
        "docs": "/docs" if settings.debug else "文档已关闭",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "app_name": settings.app_name,
        "version": settings.app_version
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """全局异常处理"""
    if settings.debug:
        # 调试模式下显示详细错误信息
        return JSONResponse(
            status_code=500,
            content={
                "detail": str(exc),
                "type": type(exc).__name__,
                "path": str(request.url)
            }
        )
    else:
        # 生产模式下隐藏错误详情
        return JSONResponse(
            status_code=500,
            content={"detail": "服务器内部错误"}
        )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level="info" if not settings.debug else "debug"
    )
