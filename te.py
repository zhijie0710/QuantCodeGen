

from backend.llm_client import HFChatModel

hf_model = HFChatModel()  # 实例化必须在 load_dotenv 之后

system_msg = "你是量化助手，帮我生成Python函数计算金融技术指标。"
user_prompt = "生成一个计算14日RSI的Python函数"

code = hf_model.invoke(user_prompt, system_prompt=system_msg)
print("生成的代码:\n", code)


'''
import requests

# ---------- 替换为你自己的 DMXAPI Token ----------
API_TOKEN = "sk-LQZ12j0dGpnJUXn8DWCrsrP69meNfEfv2YWaTyI6GenRsUeM"
MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"
API_URL = "https://www.dmxapi.cn/v1/chat/completions"

# 测试消息
messages = [
    {"role": "user", "content": "用 Python 打印 'Hello DMXAPI'"}
]

# 调用 API
response = requests.post(
    API_URL,
    headers={
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    },
    json={
        "model": MODEL,
        "messages": messages,
        "max_tokens": 100,   # 控制输出长度
        "temperature": 0.2   # 可选
    }
)

# 输出结果
print(response.json())'''