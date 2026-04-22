from PIL import Image
import numpy as np
from typing import Optional, Dict, Any

# 尝试导入cv2
try:
    import cv2
except ImportError:
    cv2 = None


def get_image_info(image_path: str) -> Dict[str, Any]:
    """获取图像信息"""
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            mode = img.mode
            format_ = img.format
        
        return {
            "width": width,
            "height": height,
            "mode": mode,
            "format": format_
        }
    except Exception as e:
        return {"error": str(e)}


def resize_image(image_path: str, output_path: str, max_size: int = 1024) -> bool:
    """调整图像大小"""
    try:
        with Image.open(image_path) as img:
            # 计算新尺寸
            width, height = img.size
            if width > height:
                new_width = max_size
                new_height = int(height * (max_size / width))
            else:
                new_height = max_size
                new_width = int(width * (max_size / height))
            
            # 调整大小
            resized_img = img.resize((new_width, new_height), Image.LANCZOS)
            resized_img.save(output_path)
        return True
    except Exception:
        return False


def detect_text_in_image(image_path: str) -> Optional[str]:
    """检测图像中的文本"""
    try:
        # 这里可以集成OCR库，如pytesseract
        # 暂时返回空字符串
        return ""
    except Exception:
        return None


def extract_chart_data(image_path: str) -> Dict[str, Any]:
    """提取图表数据"""
    try:
        # 这里可以集成图表分析库
        # 暂时返回空数据
        return {
            "chart_type": "unknown",
            "data": [],
            "labels": []
        }
    except Exception as e:
        return {"error": str(e)}
