#!/bin/bash

# 创建Conda环境
echo "创建Conda环境..."
conda create -n multi-modal-investment python=3.10 -y

# 激活环境
echo "激活环境..."
conda activate multi-modal-investment

# 安装后端依赖
echo "安装后端依赖..."
pip install -r backend/requirements.txt

# 安装前端依赖
echo "安装前端依赖..."
pip install -r frontend/requirements.txt

echo "环境创建完成！"
echo "使用以下命令激活环境："
echo "conda activate multi-modal-investment"
echo "启动后端："
echo "cd backend && python -m uvicorn app.main:app --reload"
echo "启动前端："
echo "cd frontend && streamlit run app.py"
