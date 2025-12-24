# 量化指标代码生成器（HF 免费模型版） 

## 项目概述 本项目实现了一个 **基于大模型的 Agent 服务**，能够根据用户输入的指标描述自动生成 **可运行的 Python 技术指标计算函数**。 前端使用 **Streamlit** 提供聊天式界面，后端使用 **FastAPI** 封装 Agent 服务。模型调用使用 HuggingFace 免费 API（HF_TOKEN）。

数据输入假设为日线 DataFrame，包含列：
```
date, open, high, low, close, volume, amount
```

## 功能特点

1. **Agent 功能**  
   - 接收用户指标描述（prompt），生成对应 Python 代码 
   - 支持常见技术指标，如 RSI、MACD、布林带等 
   - 输出可直接运行的函数

2. **前端界面**  
   - 聊天式界面，选择默认 prompt 或自定义指标  
   - 生成的代码在界面中高亮显示  
   - 支持复制、查看长代码

3. **后端接口**  
   - FastAPI 提供 `/generate_code` 接口  
   - LLM 封装与 Agent 封装分层，结构清晰  
   - 配置统一管理（`config.py`）

4. **默认 prompt 示例**  

```text
计算 14 日 RSI 指标
计算 MACD（12,26,9）
计算 20 日布林带
计算 ATR(14)
计算 5 / 10 / 20 日均线
```
## 项目结构
```
te/
├── backend/               <- 后端代码
│   ├── __init__.py
│   ├── config.py          <- 配置文件，包含 HF_TOKEN、模型名、温度、默认 prompt
│   ├── llm_client.py      <- LLM 封装
│   ├── agent.py           <- Agent 封装生成指标代码逻辑
│   └── main.py            <- FastAPI 后端入口
├── frontend/
│   └── app.py             <- Streamlit 前端
├── hf.env                 <- HF_TOKEN 环境变量
├── requirements.txt       <- 项目依赖
└── venv/
```

## 环境依赖
请确保安装依赖（推荐在虚拟环境中）：
```python
pip install -r requirements.txt
```

## 运行方式
### 1️⃣ 启动 FastAPI 后端
在项目根目录运行：
```python
uvicorn backend.main:app --reload
```
* 默认监听：http://127.0.0.1:8000

* 可访问：http://127.0.0.1:8000/docs 测试接口

### 2️⃣ 启动 Streamlit 前端
在另一个终端运行：
```python 
streamlit run frontend/app.py
```
打开浏览器查看界面

点击“生成代码”即可得到 Python 函数


## 总结

本项目展示了一个完整的 Agent + 前端交互 + LLM 调用流程，用户可以快速生成金融技术指标 Python 函数，便于面试展示和实际落地。
基础功能已完成，未来可继续优化体验和生成质量。
