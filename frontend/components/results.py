import streamlit as st


def result_display(result):
    """结果展示组件"""
    if not result:
        return
    
    # 显示答案
    st.markdown("### 📝 回答")
    st.markdown(result.get("answer", ""))
    
    # 显示引用来源
    sources = result.get("sources", [])
    if sources:
        st.markdown("### 📚 引用来源")
        for i, source in enumerate(sources):
            with st.expander(f"来源 {i+1}"):
                st.write(source.get("content", ""))
                if source.get("metadata"):
                    st.write("**元数据:**")
                    for key, value in source["metadata"].items():
                        st.write(f"- {key}: {value}")
    
    # 显示处理步骤
    steps = result.get("steps", [])
    if steps:
        st.markdown("### 🔄 处理步骤")
        for i, step in enumerate(steps):
            st.write(f"{i+1}. {step}")
