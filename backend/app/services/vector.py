import os
import pickle
from typing import List, Dict, Any, Optional
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.docstore.document import Document
from app.core.config import settings
from app.utils.file import ensure_directory


class VectorService:
    """向量库服务"""
    
    def __init__(self):
        self.vector_store = None
        self.embeddings = None
        self._initialize_embeddings()
        self._load_vector_store()
    
    def _initialize_embeddings(self):
        """初始化嵌入模型"""
        try:
            if settings.ARK_API_KEY and settings.EMBEDDING_MODEL:
                self.embeddings = OpenAIEmbeddings(
                    model=settings.EMBEDDING_MODEL,
                    openai_api_key=settings.ARK_API_KEY,
                    base_url=settings.ARK_BASE_URL
                )
            else:
                print("警告: 未设置ARK_API_KEY或EMBEDDING_MODEL，嵌入模型将不可用")
        except Exception as e:
            print(f"初始化嵌入模型失败: {e}")
    
    def _load_vector_store(self):
        """加载向量库"""
        try:
            print(f"尝试加载向量库，路径: {settings.VECTOR_STORE_PATH}")
            print(f"向量库目录存在: {os.path.exists(settings.VECTOR_STORE_PATH)}")
            if os.path.exists(settings.VECTOR_STORE_PATH):
                print(f"向量库文件: {os.listdir(settings.VECTOR_STORE_PATH)}")
                self.vector_store = FAISS.load_local(
                    settings.VECTOR_STORE_PATH,
                    self.embeddings,
                    allow_dangerous_deserialization=True
                )
                print("向量库加载成功")
            else:
                print("向量库目录不存在")
        except Exception as e:
            print(f"加载向量库失败: {e}")
    
    def add_documents(self, documents: List[Dict[str, Any]]) -> bool:
        """添加文档到向量库"""
        try:
            print(f"尝试添加文档到向量库，文档数量: {len(documents)}")
            
            # 检查嵌入模型是否可用
            if not self.embeddings:
                print("警告: 嵌入模型不可用，跳过添加文档到向量库")
                return False
            
            # 确保向量库目录存在
            ensure_directory(settings.VECTOR_STORE_PATH)
            print(f"向量库目录: {settings.VECTOR_STORE_PATH}")
            
            # 转换为Document对象
            docs = []
            for doc in documents:
                content = doc.get("content", "")
                metadata = doc.get("metadata", {})
                docs.append(Document(page_content=content, metadata=metadata))
                print(f"添加文档内容长度: {len(content)}")
            
            # 添加到向量库
            if self.vector_store:
                print("向现有向量库添加文档")
                self.vector_store.add_documents(docs)
            else:
                print("创建新的向量库")
                self.vector_store = FAISS.from_documents(docs, self.embeddings)
            
            # 保存向量库
            print("保存向量库")
            self.vector_store.save_local(settings.VECTOR_STORE_PATH)
            print(f"向量库保存成功，文件: {os.listdir(settings.VECTOR_STORE_PATH)}")
            
            return True
        except Exception as e:
            print(f"添加文档到向量库失败: {e}")
            return False
    
    def search(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        """搜索相关文档"""
        try:
            if not self.vector_store:
                return []
            
            # 搜索
            results = self.vector_store.similarity_search_with_score(query, k=k)
            
            # 转换结果
            search_results = []
            for doc, score in results:
                search_results.append({
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                    "score": score
                })
            
            return search_results
        except Exception as e:
            print(f"搜索文档失败: {e}")
            return []
    
    def clear(self) -> bool:
        """清空向量库"""
        try:
            self.vector_store = None
            # 删除向量库文件
            if os.path.exists(settings.VECTOR_STORE_PATH):
                for file in os.listdir(settings.VECTOR_STORE_PATH):
                    os.remove(os.path.join(settings.VECTOR_STORE_PATH, file))
            return True
        except Exception as e:
            print(f"清空向量库失败: {e}")
            return False


vector_service = VectorService()
