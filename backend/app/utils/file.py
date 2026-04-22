import os
import uuid
from pathlib import Path
from typing import Optional, Tuple
from app.core.config import settings


def ensure_directory(path: str) -> None:
    """确保目录存在"""
    os.makedirs(path, exist_ok=True)


def get_file_extension(filename: str) -> str:
    """获取文件扩展名"""
    return os.path.splitext(filename)[1].lower()


def is_allowed_extension(filename: str) -> bool:
    """检查文件扩展名是否允许"""
    return get_file_extension(filename) in settings.ALLOWED_EXTENSIONS


def generate_unique_filename(filename: str) -> str:
    """生成唯一的文件名"""
    ext = get_file_extension(filename)
    unique_id = str(uuid.uuid4())
    return f"{unique_id}{ext}"


def save_uploaded_file(file_content: bytes, filename: str) -> Tuple[str, str]:
    """保存上传的文件
    
    Args:
        file_content: 文件内容
        filename: 原始文件名
    
    Returns:
        (保存的文件名, 文件路径)
    """
    # 确保上传目录存在
    ensure_directory(settings.UPLOAD_DIR)
    
    # 生成唯一文件名
    unique_filename = generate_unique_filename(filename)
    file_path = os.path.join(settings.UPLOAD_DIR, unique_filename)
    
    # 保存文件
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return unique_filename, file_path


def get_file_size(file_path: str) -> int:
    """获取文件大小"""
    return os.path.getsize(file_path)


def delete_file(file_path: str) -> bool:
    """删除文件"""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
    except Exception:
        return False
