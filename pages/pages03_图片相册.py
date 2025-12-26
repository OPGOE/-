import streamlit as st

# 页面配置
st.set_page_config(page_title="图片相册", layout="centered")

# 隐藏默认样式
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# 图片数据
image_data = [
    {
        "url": "https://picsum.photos/id/1015/800/600",  # 风景图
        "caption": "第一张图片：山间湖泊风景"
    },
    {
        "url": "https://picsum.photos/id/237/800/600",  # 动物图
        "caption": "第二张图片：金毛犬特写"
    },
    {
        "url": "https://picsum.photos/id/1025/800/600",  # 城市图
        "caption": "第三张图片：城市街道场景"
    }
]

# 初始化会话状态
if "current_idx" not in st.session_state:
    st.session_state.current_idx = 0

# 页面布局
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.title("🖼️ 图片相册")
    current_image = image_data[st.session_state.current_idx]
    st.image(
        current_image["url"],
        width="stretch",
        caption=current_image["caption"],
        clamp=True
    )
    # 切换按钮
    btn_col1, btn_col2 = st.columns(2, gap="small")
    with btn_col1:
        if st.button("← 上一张"):
            st.session_state.current_idx = (st.session_state.current_idx - 1) % len(image_data)
            st.rerun()
    with btn_col2:
        if st.button("下一张 →"):
            st.session_state.current_idx = (st.session_state.current_idx + 1) % len(image_data)
            st.rerun()

# 图片计数
st.markdown(f"""
<div style="text-align: center; margin-top: 20px; color: #666;">
    图片 {st.session_state.current_idx + 1}/{len(image_data)}
</div>
""", unsafe_allow_html=True)
