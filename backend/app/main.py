from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core import settings, engine, Base
from app.api import api_router

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="多模态投研RAG Agent系统"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router)

# 根路径
@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用多模态投研RAG Agent系统",
        "version": settings.VERSION,
        "docs": "/docs"
    }

# 健康检查
@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}
