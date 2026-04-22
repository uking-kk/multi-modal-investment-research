from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import asyncio
from app.core.database import get_db
from app.services.agent import agent_service
from app.utils.response import ResponseBuilder

router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatRequest(BaseModel):
    """聊天请求"""
    message: str
    image_url: Optional[str] = None
    conversation_id: Optional[int] = None


class StreamResponse(BaseModel):
    """流式响应"""
    type: str  # message, done, error
    content: Optional[str] = None
    sources: Optional[List[Dict[str, Any]]] = None
    steps: Optional[List[str]] = None


@router.post("/", response_model=Dict[str, Any])
async def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """聊天接口"""
    try:
        # 处理查询
        result = agent_service.process_query(
            query=request.message,
            image_path=request.image_url
        )
        
        return ResponseBuilder.success(data=result, message="查询处理成功")
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"处理查询失败: {str(e)}"
        )


@router.post("/stream")
async def stream_chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """流式聊天接口"""
    async def generate():
        try:
            # 处理查询
            result = agent_service.process_query(
                query=request.message,
                image_path=request.image_url
            )
            
            # 模拟流式返回
            answer = result.get("answer", "")
            sources = result.get("sources", [])
            steps = result.get("steps", [])
            
            # 发送思考步骤
            for step in steps:
                yield f"data: {StreamResponse(type='message', content=f'思考: {step}').model_dump_json()}\n\n"
                await asyncio.sleep(0.5)
            
            # 发送答案（逐句）
            sentences = answer.split('。')
            for i, sentence in enumerate(sentences):
                if sentence:
                    content = sentence + ('。' if i < len(sentences) - 1 else '')
                    yield f"data: {StreamResponse(type='message', content=content).model_dump_json()}\n\n"
                    await asyncio.sleep(0.3)
            
            # 发送完成信息
            yield f"data: {StreamResponse(type='done', sources=sources).model_dump_json()}\n\n"
        except Exception as e:
            yield f"data: {StreamResponse(type='error', content=str(e)).model_dump_json()}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )
