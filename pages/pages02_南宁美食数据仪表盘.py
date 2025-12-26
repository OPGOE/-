import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------- 页面配置 ----------------------
st.set_page_config(
    page_title="南宁美食数据仪表盘",
    page_icon="🍜",
    layout="wide"
)

# ---------------------- 数据 ----------------------
shop_data = {
    "店铺名称": ["老南宁中山路粉饺", "舒记老友粉", "万国酒家", "甘家界柠檬鸭", "复记老友粉"],
    "地址": ["青秀区中山路", "青秀区七星路", "兴宁区民生路", "青秀区园湖路", "兴宁区朝阳路"],
    "人均消费(元)": [15, 12, 60, 80, 14],
    "评分": [4.8, 4.7, 4.6, 4.9, 4.7],
    "longitude": [108.332, 108.325, 108.320, 108.340, 108.318],
    "latitude": [22.815, 22.810, 22.820, 22.825, 22.812]
}
df_shops = pd.DataFrame(shop_data)

months = [f"{m}月" for m in range(1, 13)]
price_trend_data = {
    "月份": months * 5,
    "店铺名称": (["老南宁中山路粉饺"]*12) + (["舒记老友粉"]*12) + (["万国酒家"]*12) + (["甘家界柠檬鸭"]*12) + (["复记老友粉"]*12),
    "人均消费(元)": [
        15,15,16,16,17,17,18,18,18,19,19,20,
        12,12,13,13,13,14,14,14,15,15,15,16,
        60,61,62,62,63,63,64,64,65,65,66,66,
        80,81,82,82,83,83,84,85,85,86,86,87,
        14,14,15,15,15,16,16,16,17,17,17,18
    ]
}
df_trend = pd.DataFrame(price_trend_data)

# ---------------------- 页面内容 ----------------------
st.title("🍜 南宁美食数据仪表盘")

# 店铺分布地图
st.subheader("📍 南宁美食店铺分布")
st.map(df_shops[["latitude", "longitude"]], zoom=13)
st.divider()

# 店铺信息表
st.subheader("🏪 店铺信息表")
st.dataframe(df_shops[["店铺名称", "地址", "人均消费(元)", "评分"]], use_container_width=True)
st.divider()

# 消费走势折线图
st.subheader("📈 12个月人均消费走势")
fig_line = px.line(
    df_trend, 
    x="月份", 
    y="人均消费(元)", 
    color="店铺名称",
    title="各店铺月度价格变化"
)
st.plotly_chart(fig_line, use_container_width=True)
st.divider()

# 消费对比柱状图
st.subheader("📊 店铺人均消费对比")
fig_bar = px.bar(
    df_shops, 
    x="店铺名称", 
    y="人均消费(元)",
    color="评分",
    title="人均消费与评分关联"
)
st.plotly_chart(fig_bar, use_container_width=True)
st.divider()

# 消费趋势面积图
st.subheader("📉 消费趋势面积图")
fig_area = px.area(
    df_trend,
    x="月份",
    y="人均消费(元)",
    color="店铺名称",
    title="各店铺消费趋势（面积图）"
)
st.plotly_chart(fig_area, use_container_width=True)

# 美食图片
st.subheader("美食推荐图")
st.image(
    "https://k.sinaimg.cn/n/sinakd10110/372/w750h422/20231110/ddb1-ead91711ece66fc2d2e5abef7c850ea9.jpg/w700d1q75cms.jpg?by=cms_fixed_width",
    use_column_width=True,
    caption="南宁特色美食"
)
