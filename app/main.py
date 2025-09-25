from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from .api.routes import router as api_router
from .models.database import create_tables

app = FastAPI(
    title="足球博彩赔率对比系统",
    description="一个用于对比不同博彩网站赔率并发现套利机会的系统",
    version="1.0.0"
)

# CORS 中间件配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该限制为具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含API路由
app.include_router(api_router, prefix="/api/v1")

# 静态文件服务 (前端文件)
if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
async def startup_event():
    """应用启动时的初始化"""
    create_tables()

@app.get("/")
async def root():
    """根路径 - 返回前端页面或API信息"""
    if os.path.exists("static/index.html"):
        return FileResponse("static/index.html")
    else:
        return {
            "message": "足球博彩赔率对比系统 API",
            "version": "1.0.0",
            "docs": "/docs",
            "api_base": "/api/v1"
        }

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "service": "betting-odds-comparison"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)