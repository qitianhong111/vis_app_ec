import streamlit as st

# 设置网页标题
st.title("🌤️ 气象数据可视化平台 - 测试版")

# 显示一些文字说明
st.write("这是最小化测试页面，用于验证Streamlit能否正常运行并显示图片。")

# 添加一个分隔线
st.divider()

# 1. 显示本地图片
st.header("📷 测试图片显示")
st.write("下面是一张本地图片：")

# 方法1：直接显示（最简单）
image_path = "2025_6_2_3.jpg"

try:
    # 显示图片，可以指定宽度
    st.image(image_path, caption="测试图片", width=600)
    
    # 显示成功信息
    st.success("✅ 图片显示成功！")
    st.write(f"图片路径: `{image_path}`")
    
except FileNotFoundError:
    st.error(f"❌ 找不到图片文件：{image_path}")
    st.write("请确保项目目录下有名为 `test_plot.png` 的图片文件")

# 2. 添加一些基础交互控件（为后续做准备）
st.divider()
st.header("⚙️ 基础控件测试")

# 滑块
hour = st.slider("选择时效（小时）", 0, 120, 24)
st.write(f"当前选择：{hour}小时")

# 选择框
variable = st.selectbox(
    "选择气象变量",
    ["2米温度", "海平面气压", "降水量", "10米风速"]
)
st.write(f"当前选择：{variable}")

# 按钮
if st.button("点击测试"):
    st.balloons()  # 显示庆祝动画
    st.write("🎉 按钮点击成功！")

# 3. 显示当前状态
st.divider()
st.header("📊 系统状态")
st.write("如果能看到这张图片和所有控件，说明Streamlit运行正常。")
st.write("下一步：将图片替换为气象数据动态生成的图表。")