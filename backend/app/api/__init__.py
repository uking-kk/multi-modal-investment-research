from fastapi import APIRouter
from .upload import router as upload_router
from .chat import router as chat_router
from .documents import router as documents_router

# 创建主路由器
api_router = APIRouter()

# 包含子路由器
api_router.include_router(upload_router)
api_router.include_router(chat_router)
api_router.include_router(documents_router)

__all__ = ["api_router"]
