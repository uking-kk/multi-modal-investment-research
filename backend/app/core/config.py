from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """项目配置"""
    # 数据库配置
    DATABASE_URL: str = "sqlite:///./data.db"
    
    # 火山方舟配置
    ARK_API_KEY: Optional[str] = None
    ARK_BASE_URL: str = "https://ark.cn-beijing.volces.com/api/v3"
    ARK_MODEL: str = "doubao-seed-2-0-pro-260215"
    
    # 多模态模型配置
    MULTIMODAL_MODEL: str = "Qwen/Qwen-VL"
    
    # 向量库配置
    VECTOR_STORE_PATH: str = "./data/vector_store"
    EMBEDDING_MODEL: Optional[str] = None  # 暂时禁用嵌入模型，因为火山方舟中不存在text-embedding-ada-002
    
    # 文件上传配置
    UPLOAD_DIR: str = "./data/documents"
    MAX_UPLOAD_SIZE: int = 100 * 1024 * 1024  # 100MB
    ALLOWED_EXTENSIONS: set = {".pdf", ".jpg", ".jpeg", ".png", ".gif", ".txt"}
    
    # 应用配置
    APP_NAME: str = "多模态投研RAG Agent"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
