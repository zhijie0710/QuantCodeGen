import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import requests
from backend.config import DEFAULT_PROMPTS  # 引入统一管理的默认 prompt

BACKEND_URL = "http://127.0.0.1:8000/generate_code"

st.title("量化指标代码生成器 (HF 免费模型)")

selected_prompt = st.selectbox(
    "选择示例指标或输入自定义指标", DEFAULT_PROMPTS + ["自定义指标"]
)

if selected_prompt == "自定义指标":
    user_prompt = st.text_input("输入自定义指标描述")
else:
    user_prompt = selected_prompt

if st.button("生成代码"):
    if not user_prompt.strip():
        st.warning("请输入指标描述")
    else:
        try:
            response = requests.post(BACKEND_URL, json={"indicator_desc": user_prompt})
            response.raise_for_status()
            code = response.json().get("code", "")
            st.code(code, language="python")
        except Exception as e:
            st.error(f"请求失败: {e}")
