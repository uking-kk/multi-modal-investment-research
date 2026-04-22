#!/bin/bash

# 启动后端服务
echo "启动后端服务..."
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
