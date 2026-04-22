import streamlit as st
import requests
import io


def file_uploader(api_base_url, device_type='desktop'):
    """文件上传组件"""
    uploaded_files = []
    
    # 根据设备类型调整上传器
    if device_type == 'mobile':
        # 移动端：更紧凑的上传器
        st.subheader("📁 上传文件")
        files = st.file_uploader(
            "点击选择文件",
            type=["pdf", "jpg", "jpeg", "png", "gif"],
            accept_multiple_files=True,
            help="支持PDF、图片等多模态文件"
        )
    else:
        # 桌面端：标准上传器
        files = st.file_uploader(
            "选择文件",
            type=["pdf", "jpg", "jpeg", "png", "gif"],
            accept_multiple_files=True,
            help="支持PDF研报、基金合同、K线图、图表截图等"
        )
    
    if files:
        # 显示上传状态
        with st.spinner("正在处理文件..."):
            for file in files:
                # 显示文件信息
                if device_type == 'mobile':
                    # 移动端：简化显示
                    st.write(f"📄 {file.name}")
                else:
                    # 桌面端：详细显示
                    st.write(f"📄 {file.name} ({file.type}, {file.size} bytes)")
                
                # 上传文件
                try:
                    # 读取文件内容
                    file_content = file.read()
                    
                    # 准备文件数据
                    files_data = {
                        "file": (file.name, io.BytesIO(file_content), file.type)
                    }
                    
                    # 发送请求
                    response = requests.post(
                        f"{api_base_url}/api/upload",
                        files=files_data
                    )
                    
                    # 处理响应
                    if response.status_code == 200:
                        result = response.json()
                        if result.get("code") == 200:
                            st.success(f"✅ {file.name} 上传成功")
                            uploaded_files.append({
                                "id": result["data"]["id"],
                                "name": file.name,
                                "type": file.type,
                                "size": file.size
                            })
                        else:
                            st.error(f"❌ 上传失败: {result.get('message')}")
                    else:
                        st.error(f"❌ 上传失败: {response.status_code}")
                except Exception as e:
                    st.error(f"❌ 上传失败: {str(e)}")
    
    # 显示支持的文件类型
    if device_type != 'mobile':
        st.info("💡 支持的文件类型：PDF研报、基金合同、K线图、图表截图等")
    
    return uploaded_files
