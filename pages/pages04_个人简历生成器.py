import streamlit as st

# 页面基础配置
st.set_page_config(
    page_title="🔥 个人简历生成器",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 深色主题CSS
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
    color: #ffffff;
}
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.main-title {
    text-align: center;
    color: #ff6b35;
    font-size: 2.5rem;
    font-weight: bold;
    margin-bottom: 2rem;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
}
.profile-name {
    font-size: 2.2rem;
    font-weight: bold;
    color: #ff6b35;
    margin: 0;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
}
.skill-bar {
    height: 8px;
    border-radius: 4px;
    background: linear-gradient(90deg, #404040 0%, #2a2a2a 100%);
    margin: 8px 0 15px 0;
    overflow: hidden;
}
.skill-fill {
    height: 100%;
    border-radius: 4px;
    background: linear-gradient(90deg, #ff6b35 0%, #ff8c42 100%);
    box-shadow: 0 0 10px rgba(255, 107, 53, 0.5);
}
.section-title {
    color: #ff6b35;
    font-size: 1.3rem;
    font-weight: bold;
    margin: 25px 0 15px 0;
    padding-bottom: 8px;
    border-bottom: 2px solid #ff6b35;
}
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
    background: #2a2a2a !important;
    color: #ffffff !important;
    border: 1px solid #404040 !important;
    border-radius: 8px !important;
}
.stButton > button {
    background: linear-gradient(45deg, #ff6b35 0%, #ff8c42 100%) !important;
    color: #ffffff !important;
    border-radius: 8px !important;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)

# 页面标题
st.markdown('<h1 class="main-title">个人简历生成器</h1>', unsafe_allow_html=True)

# 后续可添加简历表单内容（示例）
col1, col2 = st.columns(2)
with col1:
    st.markdown('<h2 class="section-title">基本信息</h2>', unsafe_allow_html=True)
    name = st.text_input("姓名")
    phone = st.text_input("电话")
with col2:
    st.markdown('<h2 class="section-title">求职意向</h2>', unsafe_allow_html=True)
    job = st.text_input("目标岗位")
