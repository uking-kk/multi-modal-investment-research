import streamlit as st
import requests
import json
import time


def chat_interface(api_base_url, device_type='desktop', uploaded_files=None):
    """聊天界面组件"""
    # 根据设备类型调整布局
    if device_type == 'mobile':
        # 移动端：紧凑布局
        st.subheader("💬 对话")
    else:
        # 桌面端：标准布局
        st.subheader("💬 智能投研助手")
    
    # 显示聊天历史
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "sources" in message and message["sources"]:
                with st.expander("📚 引用来源" if device_type != 'mobile' else "来源"):
                    for i, source in enumerate(message["sources"]):
                        st.write(f"**来源 {i+1}:**")
                        st.write(source["content"])
    
    # 输入框
    if device_type == 'mobile':
        user_input = st.chat_input("输入问题...")
    else:
        user_input = st.chat_input("请输入您的问题，例如：'分析这份研报的主要观点' 或 '解读这个K线图的趋势'")
    
    if user_input:
        # 添加用户消息到聊天历史
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })
        
        # 显示用户消息
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # 显示助手消息（流式）
        with st.chat_message("assistant"):
            # 创建占位符
            assistant_response = st.empty()
            full_response = ""
            sources = []
            
            # 显示加载状态
            with st.spinner("正在分析..."):
                # 发送请求
                try:
                    # 准备请求数据
                    request_data = {"message": user_input}
                    
                    # 如果有上传的文件，选择最新的文件作为image_url
                    if uploaded_files and len(uploaded_files) > 0:
                        # 获取最新上传的文件
                        latest_file = uploaded_files[-1]
                        # 构建文件URL（这里假设后端会存储文件并提供访问路径）
                        request_data["image_url"] = f"/api/files/{latest_file['id']}"
                    
                    # 使用流式接口
                    response = requests.post(
                        f"{api_base_url}/api/chat/stream",
                        json=request_data,
                        stream=True
                    )
                    
                    # 处理流式响应
                    for line in response.iter_lines():
                        if line:
                            # 解析数据
                            data = line.decode("utf-8").replace("data: ", "")
                            try:
                                message = json.loads(data)
                                
                                if message["type"] == "message":
                                    full_response += message["content"] + " "
                                    assistant_response.markdown(full_response)
                                elif message["type"] == "done":
                                    sources = message.get("sources", [])
                                elif message["type"] == "error":
                                    st.error(f"❌ 处理失败: {message['content']}")
                            except json.JSONDecodeError:
                                pass
                except Exception as e:
                    st.error(f"❌ 发送请求失败: {str(e)}")
            
            # 添加助手消息到聊天历史
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": full_response.strip(),
                "sources": sources
            })
            
            # 显示引用来源
            if sources:
                with st.expander("📚 引用来源" if device_type != 'mobile' else "来源"):
                    for i, source in enumerate(sources):
                        st.write(f"**来源 {i+1}:**")
                        st.write(source["content"])
    
    # 移动端显示快捷问题
    if device_type == 'mobile':
        st.write("💡 快捷问题:")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("分析研报"):
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": "分析上传的研报主要观点"
                })
                # 这里可以添加自动发送逻辑
        with col2:
            if st.button("解读图表"):
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": "解读上传的图表数据"
                })
                # 这里可以添加自动发送逻辑
