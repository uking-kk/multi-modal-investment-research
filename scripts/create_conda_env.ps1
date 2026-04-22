# 创建Conda环境
Write-Host "创建Conda环境..." -ForegroundColor Green
conda create -n multi-modal-investment python=3.10 -y

# 激活环境
Write-Host "激活环境..." -ForegroundColor Green
conda activate multi-modal-investment

# 安装后端依赖
Write-Host "安装后端依赖..." -ForegroundColor Green
pip install -r backend/requirements.txt

# 安装前端依赖
Write-Host "安装前端依赖..." -ForegroundColor Green
pip install -r frontend/requirements.txt

Write-Host "环境创建完成！" -ForegroundColor Green
Write-Host "使用以下命令激活环境：" -ForegroundColor Yellow
Write-Host "conda activate multi-modal-investment" -ForegroundColor Cyan
Write-Host "启动后端：" -ForegroundColor Yellow
Write-Host "cd backend; python -m uvicorn app.main:app --reload" -ForegroundColor Cyan
Write-Host "启动前端：" -ForegroundColor Yellow
Write-Host "cd frontend; streamlit run app.py" -ForegroundColor Cyan
