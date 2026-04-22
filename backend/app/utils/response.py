from typing import Optional, Dict, Any, Union
from fastapi import HTTPException, status


class ResponseBuilder:
    """响应构建器"""
    
    @staticmethod
    def success(data: Any = None, message: str = "操作成功") -> Dict[str, Any]:
        """成功响应"""
        return {
            "code": 200,
            "message": message,
            "data": data
        }
    
    @staticmethod
    def error(code: int = 400, message: str = "操作失败") -> Dict[str, Any]:
        """错误响应"""
        return {
            "code": code,
            "message": message,
            "data": None
        }
    
    @staticmethod
    def pagination(data: Any, total: int, page: int, page_size: int) -> Dict[str, Any]:
        """分页响应"""
        return {
            "code": 200,
            "message": "操作成功",
            "data": data,
            "pagination": {
                "total": total,
                "page": page,
                "page_size": page_size,
                "total_pages": (total + page_size - 1) // page_size
            }
        }


def raise_http_exception(
    status_code: int = status.HTTP_400_BAD_REQUEST,
    detail: str = "请求错误"
) -> HTTPException:
    """抛出HTTP异常"""
    raise HTTPException(status_code=status_code, detail=detail)


def handle_exception(e: Exception) -> Dict[str, Any]:
    """处理异常"""
    return ResponseBuilder.error(
        code=500,
        message=f"服务器内部错误: {str(e)}"
    )
