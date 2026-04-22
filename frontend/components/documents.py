import streamlit as st
import requests


def document_manager(api_base_url, device_type='desktop'):
    """文档管理组件"""
    # 根据设备类型调整布局
    if device_type == 'mobile':
        # 移动端：紧凑布局
        st.subheader("📁 文档管理")
    
    # 获取文档列表
    try:
        response = requests.get(f"{api_base_url}/api/documents")
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 200:
                documents = result.get("data", [])
                
                if documents:
                    if device_type != 'mobile':
                        st.write("### 📁 上传的文档")
                    else:
                        st.write("📁 上传的文档")
                    
                    # 显示文档列表
                    for doc in documents:
                        if device_type == 'mobile':
                            # 移动端：简化显示
                            with st.expander(f"📄 {doc['filename']}"):
                                st.write(f"**类型:** {doc['file_type']}")
                                st.write(f"**大小:** {doc['size']} bytes")
                                st.write(f"**状态:** {'已处理' if doc['processed'] else '未处理'}")
                                
                                # 删除按钮
                                if st.button("删除", key=f"delete_{doc['id']}"):
                                    try:
                                        delete_response = requests.delete(
                                            f"{api_base_url}/api/documents/{doc['id']}"
                                        )
                                        if delete_response.status_code == 200:
                                            delete_result = delete_response.json()
                                            if delete_result.get("code") == 200:
                                                st.success(f"✅ 删除成功")
                                                # 刷新页面
                                                st.experimental_rerun()
                                            else:
                                                st.error(f"❌ 删除失败: {delete_result.get('message')}")
                                        else:
                                            st.error(f"❌ 删除失败: {delete_response.status_code}")
                                    except Exception as e:
                                        st.error(f"❌ 删除失败: {str(e)}")
                        else:
                            # 桌面端：详细显示
                            with st.expander(f"📄 {doc['filename']}"):
                                st.write(f"**文件类型:** {doc['file_type']}")
                                st.write(f"**文件大小:** {doc['size']} bytes")
                                st.write(f"**处理状态:** {'已处理' if doc['processed'] else '未处理'}")
                                st.write(f"**上传时间:** {doc['created_at']}")
                                
                                # 删除按钮
                                if st.button(f"删除 {doc['filename']}", key=f"delete_{doc['id']}"):
                                    try:
                                        delete_response = requests.delete(
                                            f"{api_base_url}/api/documents/{doc['id']}"
                                        )
                                        if delete_response.status_code == 200:
                                            delete_result = delete_response.json()
                                            if delete_result.get("code") == 200:
                                                st.success(f"✅ {doc['filename']} 删除成功")
                                                # 刷新页面
                                                st.experimental_rerun()
                                            else:
                                                st.error(f"❌ 删除失败: {delete_result.get('message')}")
                                        else:
                                            st.error(f"❌ 删除失败: {delete_response.status_code}")
                                    except Exception as e:
                                        st.error(f"❌ 删除失败: {str(e)}")
                else:
                    st.info("📭 还没有上传任何文档")
            else:
                st.error(f"❌ 获取文档列表失败: {result.get('message')}")
        else:
            st.error(f"❌ 获取文档列表失败: {response.status_code}")
    except Exception as e:
        st.error(f"❌ 获取文档列表失败: {str(e)}")
