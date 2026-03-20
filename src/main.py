import streamlit as st
import cv2
import numpy as np
from PIL import Image

# 页面配置
st.set_page_config(
    page_title="人脸识别系统",
    page_icon="👤",
    layout="wide"
)

# 标题
st.title("👤 人工智能通识作业03：人脸识别系统")
st.divider()

# 侧边栏：上传图片
st.sidebar.header("📷 上传图片")
uploaded_file = st.sidebar.file_uploader(
    "选择人脸图片（支持 jpg/png）",
    type=["jpg", "png"]
)

# 核心逻辑：人脸检测
if uploaded_file:
    # 读取图片
    image = Image.open(uploaded_file)
    img = np.array(image)
    
    # 分栏展示：原始图 + 结果图
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("原始图片")
        st.image(image, use_column_width=True)
    
    with col2:
        st.subheader("检测结果")
        # 转为灰度图，用OpenCV检测人脸
        img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        faces = face_cascade.detectMultiScale(img_gray, scaleFactor=1.1, minNeighbors=4)
        
        # 绘制人脸框
        img_result = img.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(img_result, (x, y), (x+w, y+h), (0, 0, 255), 2)
        
        # 展示结果
        st.image(img_result, use_column_width=True)
        st.success(f"✅ 检测到 {len(faces)} 个人脸！")
else:
    st.info("请在左侧上传一张含人脸的图片，开始检测～")

st.divider()
st.caption("GitHub: elle205 | 人工智能通识作业03")