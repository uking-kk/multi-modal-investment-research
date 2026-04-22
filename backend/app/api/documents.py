from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any, List
from app.core.database import get_db
from app.services.document import document_service
from app.utils.response import ResponseBuilder

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.get("/", response_model=Dict[str, Any])
async def get_documents(
    db: Session = Depends(get_db)
):
    """获取文档列表"""
    try:
        # 获取文档列表（暂时使用固定用户ID 1）
        documents = document_service.get_documents(db=db, user_id=1)
        
        # 转换为响应格式
        document_list = []
        for doc in documents:
            document_list.append({
                "id": doc.id,
                "filename": doc.filename,
                "file_type": doc.file_type,
                "size": doc.size,
                "processed": doc.processed,
                "created_at": doc.created_at
            })
        
        return ResponseBuilder.success(data=document_list, message="获取文档列表成功")
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"获取文档列表失败: {str(e)}"
        )


@router.get("/{document_id}", response_model=Dict[str, Any])
async def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """获取单个文档"""
    try:
        # 获取文档（暂时使用固定用户ID 1）
        document = document_service.get_document(
            db=db,
            document_id=document_id,
            user_id=1
        )
        
        if not document:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在"
            )
        
        # 转换为响应格式
        doc_data = {
            "id": document.id,
            "filename": document.filename,
            "file_type": document.file_type,
            "size": document.size,
            "processed": document.processed,
            "created_at": document.created_at
        }
        
        return ResponseBuilder.success(data=doc_data, message="获取文档成功")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"获取文档失败: {str(e)}"
        )


@router.delete("/{document_id}", response_model=Dict[str, Any])
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """删除文档"""
    try:
        # 删除文档（暂时使用固定用户ID 1）
        success = document_service.delete_document(
            db=db,
            document_id=document_id,
            user_id=1
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="文档不存在或删除失败"
            )
        
        return ResponseBuilder.success(message="删除文档成功")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"删除文档失败: {str(e)}"
        )
