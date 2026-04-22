import streamlit as st
import requests
import json
import time
from components.uploader import file_uploader
from components.chat import chat_interface
from components.documents import document_manager
from components.results import result_display

# 配置页面
st.set_page_config(
    page_title="多模态投研RAG Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="auto"
)

# 后端API地址
API_BASE_URL = "http://localhost:8000"

# 响应式布局配置
def get_device_type():
    """获取设备类型"""
    import streamlit as st
    width = st.session_state.get('width', 1000)
    if width < 768:
        return 'mobile'
    elif width < 1024:
        return 'tablet'
    else:
        return 'desktop'

# 监听窗口大小变化
st.markdown("""
<script>
window.addEventListener('resize', function() {
    const width = window.innerWidth;
    fetch('/_stcore/streamlit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            type: 'set_session_state',
            data: {
                width: width
            }
        })
    });
});
</script>
""", unsafe_allow_html=True)

# 侧边栏导航
st.sidebar.title("📊 多模态投研系统")

# 导航选项
nav_option = st.sidebar.radio(
    "导航",
    ["💬 对话", "📁 文档管理", "ℹ️ 关于"]
)

# 获取设备类型
device_type = get_device_type()

# 主内容区域
if nav_option == "💬 对话":
    st.title("💬 多模态投研助手")
    
    # 初始化会话状态
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    if "uploaded_files" not in st.session_state:
        st.session_state.uploaded_files = []
    
    # 根据设备类型调整布局
    if device_type == 'mobile':
        # 移动端：垂直布局
        with st.expander("📁 上传文件", expanded=True):
            uploaded_files = file_uploader(API_BASE_URL, device_type=device_type)
            if uploaded_files:
                st.session_state.uploaded_files = uploaded_files
        
        # 聊天界面
        chat_interface(API_BASE_URL, device_type=device_type, uploaded_files=st.session_state.uploaded_files)
    else:
        # 桌面端：水平布局
        col1, col2 = st.columns([1, 2])
        
        with col1:
            with st.expander("📁 上传文件", expanded=True):
                uploaded_files = file_uploader(API_BASE_URL, device_type=device_type)
                if uploaded_files:
                    st.session_state.uploaded_files = uploaded_files
        
        with col2:
            chat_interface(API_BASE_URL, device_type=device_type, uploaded_files=st.session_state.uploaded_files)

elif nav_option == "📁 文档管理":
    st.title("📁 文档管理")
    document_manager(API_BASE_URL, device_type=device_type)

elif nav_option == "ℹ️ 关于":
    st.title("ℹ️ 关于系统")
    st.markdown("""
    ## 多模态投研RAG Agent系统
    
    ### 功能特点
    - 📄 支持上传PDF研报、基金合同
    - 📊 支持上传K线图、图表截图
    - 🔍 基于RAG的智能问答
    - 🤖 支持Agent多步推理
    - ⚡ 流式返回回答
    
    ### 技术栈
    - 前端：Streamlit
    - 后端：FastAPI
    - 数据库：SQLite + SQLAlchemy
    - AI核心：LangChain + LangGraph + FAISS
    - 多模态：Qwen-VL / MiniCPM-V
    
    ### 用途
    本系统旨在为投研人员提供智能的文档分析和问答服务，帮助快速理解研报内容、分析图表数据，提高投研效率。
    """)
