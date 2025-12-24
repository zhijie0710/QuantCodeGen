import os
from dotenv import load_dotenv

# 加载 hf.env 文件
load_dotenv("hf.env", override=True)

HF_TOKEN = os.environ.get("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("HF_TOKEN 未设置，请检查 hf.env 文件")

# 模型名称，可换为其他免费模型
MODEL_NAME = "openai/gpt-oss-120b"

# 生成文本或代码的温度
TEMPERATURE = 0.2

# 最大生成长度
MAX_TOKENS = 3000

# 默认 prompt 选项，统一管理
DEFAULT_PROMPTS = [
    "计算 14 日 RSI 指标",
    "计算 MACD（12,26,9）",
    "计算 20 日布林带",
    "计算 ATR(14)",
    "计算 5 / 10 / 20 日均线",
]
