import os
from typing import Optional, Dict, Any, List
from PIL import Image
from app.core.config import settings
from app.utils.image import extract_chart_data, detect_text_in_image
from .ark_service import ark_service


class MultimodalService:
    """多模态解析服务"""
    
    def __init__(self):
        pass
    
    def process_text(self, text: str) -> Dict[str, Any]:
        """处理文本内容"""
        try:
            # 简单的文本处理
            # 文本摘要（简单实现）
            sentences = text.split('.')
            summary = '. '.join(sentences[:3]) + '.' if sentences else text
            
            # 关键词提取（简单实现）
            words = text.split()
            keywords = list(set([word for word in words if len(word) > 3]))[:5]
            
            return {
                "summary": summary,
                "keywords": keywords,
                "original_text": text
            }
        except Exception as e:
            return {"error": str(e)}
    
    def process_text_file(self, file_path: str) -> Dict[str, Any]:
        """处理文本文件"""
        try:
            # 读取文件内容
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            
            # 调用process_text处理文本
            return self.process_text(text)
        except Exception as e:
            return {"error": str(e)}
    
    def process_image(self, image_path: str) -> Dict[str, Any]:
        """处理图像内容"""
        try:
            # 读取图像
            image = Image.open(image_path)
            
            # 简单的图像描述
            width, height = image.size
            mode = image.mode
            basic_description = f"图像尺寸: {width}x{height}, 模式: {mode}"
            
            # 提取图表数据
            chart_data = extract_chart_data(image_path)
            
            # 检测文本
            text = detect_text_in_image(image_path)
            
            # 使用火山方舟分析图像
            ark_result = ark_service.analyze_image(image_path)
            
            # 构建回答
            answer = ark_result.get("description", "火山方舟分析不可用")
            
            # 构建来源
            sources = [
                {"content": basic_description, "metadata": {"source": "图像基本信息"}},
                {"content": f"检测到的文本: {text}", "metadata": {"source": "图像文本检测"}}
            ]
            
            if chart_data:
                sources.append({"content": f"图表数据: {chart_data}", "metadata": {"source": "图表数据提取"}})
            
            return {
                "answer": answer,
                "sources": sources,
                "basic_description": basic_description,
                "ark_description": ark_result.get("description", "火山方舟分析不可用"),
                "chart_data": chart_data,
                "text": text
            }
        except Exception as e:
            return {
                "answer": f"分析图片时发生错误: {str(e)}",
                "sources": [],
                "error": str(e)
            }
    
    def process_pdf(self, pdf_path: str) -> Dict[str, Any]:
        """处理PDF文档"""
        try:
            # 这里可以集成PDF解析库，如PyPDF2或pdfplumber
            # 暂时返回空数据
            return {
                "text": "PDF文本内容",
                "pages": 1,
                "images": []
            }
        except Exception as e:
            return {"error": str(e)}
    
    def process_multimodal(self, text: Optional[str] = None, image_path: Optional[str] = None, pdf_path: Optional[str] = None) -> Dict[str, Any]:
        """处理多模态内容"""
        try:
            result = {}
            
            if text:
                text_result = self.process_text(text)
                result["text"] = text_result
            
            if image_path:
                image_result = self.process_image(image_path)
                result["image"] = image_result
            
            if pdf_path:
                pdf_result = self.process_pdf(pdf_path)
                result["pdf"] = pdf_result
            
            # 使用火山方舟处理多模态内容
            if text or image_path:
                # 这里可以添加图像上传逻辑，将本地图像上传到可访问的URL
                # 暂时使用示例URL
                image_url = "https://ark-project.tos-cn-beijing.volces.com/doc_image/ark_demo_img_1.png" if image_path else None
                ark_result = ark_service.process_multimodal(text, image_url)
                result["ark_response"] = ark_result.get("response", "火山方舟响应不可用")
            
            return result
        except Exception as e:
            return {"error": str(e)}


multimodal_service = MultimodalService()
