import os
from typing import Optional, Dict, Any, List
from openai import OpenAI
from app.core.config import settings


class ArkService:
    """火山方舟服务"""
    
    def __init__(self):
        """初始化火山方舟服务"""
        self.client = None
        self._initialize_client()
    
    def _initialize_client(self):
        """初始化客户端"""
        try:
            if settings.ARK_API_KEY:
                self.client = OpenAI(
                    base_url=settings.ARK_BASE_URL,
                    api_key=settings.ARK_API_KEY,
                )
                print("火山方舟客户端初始化成功")
            else:
                print("警告: 未设置ARK_API_KEY，火山方舟功能将不可用")
        except Exception as e:
            print(f"初始化火山方舟客户端失败: {e}")
    
    def generate_response(self, prompt: str, image_url: Optional[str] = None) -> Optional[str]:
        """生成响应"""
        try:
            if not self.client:
                return "火山方舟服务未初始化"
            
            input_data = []
            
            # 添加图像
            if image_url:
                input_data.append({
                    "type": "input_image",
                    "image_url": image_url
                })
            
            # 添加文本
            input_data.append({
                "type": "input_text",
                "text": prompt
            })
            
            response = self.client.responses.create(
                model=settings.ARK_MODEL,
                input=[
                    {
                        "role": "user",
                        "content": input_data
                    }
                ]
            )
            
            # 检查响应格式
            if hasattr(response, 'choices') and len(response.choices) > 0:
                if hasattr(response.choices[0], 'message') and hasattr(response.choices[0].message, 'content'):
                    return response.choices[0].message.content
            
            # 尝试直接访问响应的content属性（火山方舟可能有不同的响应格式）
            if hasattr(response, 'content'):
                return response.content
            
            # 尝试将响应转换为字典并获取内容
            if isinstance(response, dict):
                if 'choices' in response and len(response['choices']) > 0:
                    if 'message' in response['choices'][0] and 'content' in response['choices'][0]['message']:
                        return response['choices'][0]['message']['content']
                if 'content' in response:
                    return response['content']
            
            # 如果以上都失败，返回响应的字符串表示
            return str(response)
        except Exception as e:
            print(f"调用火山方舟API失败: {e}")
            return f"调用API失败: {str(e)}"
    
    def analyze_image(self, image_path: str) -> Dict[str, Any]:
        """分析图像"""
        try:
            # 这里可以添加图像上传逻辑，将本地图像上传到可访问的URL
            # 暂时使用示例URL
            image_url = "https://ark-project.tos-cn-beijing.volces.com/doc_image/ark_demo_img_1.png"
            
            prompt = "你看见了什么？请详细描述图像内容。"
            description = self.generate_response(prompt, image_url)
            
            return {
                "description": description,
                "image_url": image_url
            }
        except Exception as e:
            return {"error": str(e)}
    
    def process_multimodal(self, text: Optional[str] = None, image_url: Optional[str] = None) -> Dict[str, Any]:
        """处理多模态内容"""
        try:
            if not text:
                text = "请分析这个内容"
            
            response = self.generate_response(text, image_url)
            
            return {
                "response": response,
                "text": text,
                "image_url": image_url
            }
        except Exception as e:
            return {"error": str(e)}


ark_service = ArkService()
