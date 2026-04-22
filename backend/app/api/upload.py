from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.document import document_service
from app.utils.response import ResponseBuilder
from typing import Dict, Any

router = APIRouter(prefix="/api/upload", tags=["upload"])


@router.post("/", response_model=Dict[str, Any])
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """上传文件"""
    try:
        # 读取文件内容
        file_content = await file.read()
        
        # 上传文档（暂时使用固定用户ID 1）
        result = document_service.upload_document(
            db=db,
            user_id=1,
            file_content=file_content,
            filename=file.filename
        )
        
        if "error" in result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["error"]
            )
        
        return ResponseBuilder.success(data=result, message="文件上传成功")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"上传文件失败: {str(e)}"
        )
