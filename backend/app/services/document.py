import os
from typing import Optional, Dict, Any, List
from sqlalchemy.orm import Session
from app.models import Document, User
from app.utils.file import (
    save_uploaded_file,
    get_file_size,
    is_allowed_extension,
    delete_file
)
from app.services.multimodal import multimodal_service
from app.services.vector import vector_service
from app.services.rag import rag_service


class DocumentService:
    """文档处理服务"""
    
    def upload_document(self, db: Session, user_id: int, file_content: bytes, filename: str) -> Dict[str, Any]:
        """上传文档"""
        try:
            # 检查文件扩展名
            if not is_allowed_extension(filename):
                return {"error": "不支持的文件类型"}
            
            # 保存文件
            unique_filename, file_path = save_uploaded_file(file_content, filename)
            file_size = get_file_size(file_path)
            file_type = os.path.splitext(filename)[1].lstrip('.')
            
            # 创建文档记录
            document = Document(
                user_id=user_id,
                filename=filename,
                file_path=file_path,
                file_type=file_type,
                size=file_size,
                processed=False
            )
            db.add(document)
            db.commit()
            db.refresh(document)
            
            # 处理文档内容
            self.process_document(document.id, db)
            
            return {
                "id": document.id,
                "filename": document.filename,
                "file_type": document.file_type,
                "size": document.size,
                "created_at": document.created_at
            }
        except Exception as e:
            return {"error": str(e)}
    
    def process_document(self, document_id: int, db: Session) -> bool:
        """处理文档"""
        try:
            # 获取文档
            document = db.query(Document).filter(Document.id == document_id).first()
            if not document:
                return False
            
            # 根据文件类型处理
            if document.file_type.lower() == "pdf":
                result = multimodal_service.process_pdf(document.file_path)
            elif document.file_type.lower() in ["jpg", "jpeg", "png", "gif"]:
                result = multimodal_service.process_image(document.file_path)
            elif document.file_type.lower() == "txt":
                result = multimodal_service.process_text_file(document.file_path)
            else:
                return False
            
            # 准备文档元数据
            metadata = {
                "document_id": document.id,
                "filename": document.filename,
                "file_type": document.file_type
            }
            
            # 将处理结果添加到向量库
            try:
                if "summary" in result:
                    # 为文本文件添加到向量库（使用语义分块）
                    content = result.get("original_text", "")
                    if content:
                        # 语义分块
                        chunks = rag_service.split_documents(content, metadata)
                        vector_service.add_documents(chunks)
                elif "text" in result:
                    # 为PDF添加到向量库（使用语义分块）
                    content = result.get("text", "")
                    if content:
                        # 语义分块
                        chunks = rag_service.split_documents(content, metadata)
                        vector_service.add_documents(chunks)
                elif "description" in result:
                    # 为图像添加到向量库
                    content = result.get("description", "")
                    if content:
                        vector_service.add_documents([{
                            "content": content,
                            "metadata": metadata
                        }])
            except Exception as e:
                print(f"添加到向量库失败: {e}")
            
            # 更新处理状态
            document.processed = True
            db.commit()
            
            return True
        except Exception as e:
            print(f"处理文档失败: {e}")
            return False
    
    def get_documents(self, db: Session, user_id: int) -> List[Document]:
        """获取用户的文档列表"""
        return db.query(Document).filter(Document.user_id == user_id).order_by(Document.created_at.desc()).all()
    
    def get_document(self, db: Session, document_id: int, user_id: int) -> Optional[Document]:
        """获取单个文档"""
        return db.query(Document).filter(
            Document.id == document_id,
            Document.user_id == user_id
        ).first()
    
    def delete_document(self, db: Session, document_id: int, user_id: int) -> bool:
        """删除文档"""
        try:
            # 获取文档
            document = self.get_document(db, document_id, user_id)
            if not document:
                return False
            
            # 删除文件
            delete_file(document.file_path)
            
            # 删除数据库记录
            db.delete(document)
            db.commit()
            
            return True
        except Exception:
            return False


document_service = DocumentService()
