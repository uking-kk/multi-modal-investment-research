# 多模态投研RAG Agent系统

## 项目简介

多模态投研RAG Agent系统是一个基于人工智能的投研辅助工具，支持上传PDF研报、基金合同、K线图、图表截图等多模态数据，并通过RAG（检索增强生成）和Agent技术提供智能问答和分析服务。

## 功能特点

- 📄 **多模态支持**：支持上传PDF研报、基金合同、K线图、图表截图等多种类型的文件
- 🔍 **智能检索**：基于FAISS向量库的高效检索，确保回答有据可查
- 🤖 **Agent推理**：支持多步推理和工具调用，提供更智能的分析能力
- ⚡ **流式返回**：实时显示回答过程，提升用户体验
- 📊 **可视化界面**：基于Streamlit的交互式前端，操作简单直观
- 🗄️ **数据管理**：完整的文档管理功能，支持上传、查看和删除文档

## 技术栈

### 后端
- **框架**：FastAPI
- **数据库**：SQLite + SQLAlchemy ORM
- **AI核心**：LangChain + LangGraph + FAISS
- **多模态**：Qwen-VL / MiniCPM-V
- **环境管理**：Conda + pip

### 前端
- **框架**：Streamlit
- **通信**：Requests

## 项目结构

```
multi-modal-investment-research/
├── backend/              # 后端代码
│   ├── app/              # 应用代码
│   │   ├── api/          # API接口
│   │   ├── core/         # 核心配置
│   │   ├── models/       # 数据库模型
│   │   ├── services/     # 业务服务
│   │   ├── utils/        # 工具函数
│   │   └── main.py       # 应用入口
│   ├── requirements.txt  # 后端依赖
│   ├── start.sh          # 启动脚本（Linux）
│   └── start.ps1         # 启动脚本（Windows）
├── frontend/             # 前端代码
│   ├── app.py            # Streamlit应用
│   ├── components/       # 前端组件
│   ├── utils/            # 工具函数
│   └── requirements.txt  # 前端依赖
├── data/                 # 数据存储
│   ├── documents/        # 上传的文档
│   └── vector_store/     # 向量库存储
├── scripts/              # 脚本文件
│   ├── create_conda_env.sh     # 环境创建脚本（Linux）
│   └── create_conda_env.ps1    # 环境创建脚本（Windows）
└── README.md             # 项目说明
```

## 环境搭建

### 1. 前提条件

- Python 3.10+
- Conda 环境管理工具

### 2. 创建环境

#### Linux/Mac
```bash
# 执行环境创建脚本
./scripts/create_conda_env.sh
```

#### Windows
```powershell
# 执行环境创建脚本
.criptsreate_conda_env.ps1
```

### 3. 手动安装（可选）

如果脚本执行失败，可以手动执行以下步骤：

```bash
# 创建Conda环境
conda create -n multi-modal-investment python=3.10 -y

# 激活环境
conda activate multi-modal-investment

# 安装后端依赖
pip install -r backend/requirements.txt

# 安装前端依赖
pip install -r frontend/requirements.txt
```

## 启动方式

### 1. 启动后端

#### Linux/Mac
```bash
cd backend
./start.sh
```

#### Windows
```powershell
cd backend
.tart.ps1
```

后端服务将在 `http://localhost:8000` 启动，API文档可访问 `http://localhost:8000/docs`。

### 2. 启动前端

```bash
cd frontend
streamlit run app.py
```

前端应用将在浏览器中打开，默认地址为 `http://localhost:8501`。

## 使用说明

### 1. 上传文件

- 在左侧导航栏选择"💬 对话"
- 在"📁 上传文件"区域点击"浏览文件"按钮
- 选择要上传的PDF或图像文件
- 等待上传完成，系统会自动处理文件内容

### 2. 智能问答

- 在聊天输入框中输入您的问题
- 点击发送按钮或按Enter键
- 系统会实时显示回答过程
- 回答完成后，会显示引用的来源文档

### 3. 文档管理

- 在左侧导航栏选择"📁 文档管理"
- 查看已上传的文档列表
- 点击文档名称展开详情
- 可以删除不需要的文档

## 注意事项

1. **API密钥配置**：
   - 项目使用火山方舟API，需要在 `backend/.env` 文件中配置 `LLM_API_KEY`
   - 示例：`LLM_API_KEY=your_api_key_here`

2. **文件大小限制**：
   - 默认最大上传文件大小为100MB
   - 可以在 `backend/app/core/config.py` 中修改 `MAX_UPLOAD_SIZE` 配置

3. **支持的文件类型**：
   - PDF文档
   - 图像文件（jpg、jpeg、png、gif）

4. **性能优化**：
   - 对于大型PDF文档，处理时间可能较长
   - 建议将大型文档拆分为多个小文件上传

## 未来规划

1. **模型优化**：
   - 接入更多多模态模型
   - 支持模型微调

2. **功能扩展**：
   - 支持更多文件类型（Excel、Word等）
   - 集成实时市场数据
   - 提供更丰富的图表分析功能

3. **性能提升**：
   - 优化向量检索速度
   - 实现分布式处理

4. **用户体验**：
   - 增加用户认证系统
   - 支持多用户协作
   - 提供更丰富的可视化界面

## 许可证

MIT License

## 评测报告

### 测试环境
- **运行环境**：本地环境
- **Python版本**：基于Anaconda环境（D:\anaconda3）
- **系统地址**：http://localhost:8000

### 测试样本统计
- **测试文件总数**：3个
- **PDF文件**：1个（H3_AP202604061821030708_1.pdf）
- **图片文件**：2个（屏幕截图 2026-04-06 184017.png、屏幕截图 2026-04-06 184041.png）

### 成功率统计
- **成功数**：3个
- **失败数**：0个
- **成功率**：100.00%

### 失败案例分析
本次测试无失败案例，所有测试文件均成功处理。

### 结论与展望
#### 系统现状
多模态投研Agent系统在测试中表现良好，能够成功处理PDF文档和图片文件的分析请求，实现了100%的成功率。系统能够正确上传文件并对不同类型的文件（PDF和图片）生成相应的分析结果。

#### 后续优化方向
1. 增加更多测试样本，包括更复杂的表格和图表
2. 测试更长的文档，验证系统的处理能力
3. 优化响应速度，减少文件处理时间
4. 增强对复杂金融数据的分析能力
5. 提高系统的稳定性和容错能力

## 联系方式

如有问题或建议，请联系项目维护者。
