import requests
import json


def api_request(method, url, **kwargs):
    """API请求封装"""
    try:
        response = requests.request(method, url, **kwargs)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API请求失败: {e}")
        return {"code": 500, "message": f"请求失败: {str(e)}", "data": None}


def get_documents(api_base_url):
    """获取文档列表"""
    return api_request("GET", f"{api_base_url}/api/documents")


def upload_file(api_base_url, file):
    """上传文件"""
    files = {"file": file}
    return api_request("POST", f"{api_base_url}/api/upload", files=files)


def delete_document(api_base_url, document_id):
    """删除文档"""
    return api_request("DELETE", f"{api_base_url}/api/documents/{document_id}")


def chat(api_base_url, message, image_url=None):
    """聊天"""
    data = {"message": message, "image_url": image_url}
    return api_request("POST", f"{api_base_url}/api/chat", json=data)


def stream_chat(api_base_url, message, image_url=None):
    """流式聊天"""
    data = {"message": message, "image_url": image_url}
    try:
        response = requests.post(
            f"{api_base_url}/api/chat/stream",
            json=data,
            stream=True
        )
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        print(f"流式请求失败: {e}")
        return None
