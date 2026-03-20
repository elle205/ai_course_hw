# HW03 人脸识别系统
《人工智能通识》课程作业03，基于face_recognition（dlib）实现人脸检测/特征编码，Streamlit搭建可交互Web界面。

## 项目信息
- 开发环境：Python 3.8+/Git Bash/VS Code
- 核心依赖：face_recognition、Streamlit、opencv-python、numpy
- 功能：图片上传/示例图选择、人脸检测、128维特征编码、人脸框选、可选人脸库比对识别

## 项目结构
├── src/ # 核心代码目录│ └── main.py # 主程序文件├── tests/ # 测试资源目录│ └── test_images/ # 测试图片存放目录├── README.md # 项目说明文档└── requirements.txt # 项目依赖清单

## 快速运行
1.  安装依赖：
    ```bash
    pip install -r requirements.txt
    streamlit run src/main.py
