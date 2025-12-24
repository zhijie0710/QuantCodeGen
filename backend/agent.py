from backend.llm_client import HFChatModel

class IndicatorAgent:
    """
    Agent 用于生成金融技术指标的 Python 代码
    """
    def __init__(self):
        self.model = HFChatModel()

    def generate_code(self, indicator_desc: str) -> str:
        """
        indicator_desc: 指标描述，例如 "计算14日RSI"
        """
        system_prompt = (
            "你是量化助手，帮我生成Python函数计算金融技术指标。"
            "输入数据为DataFrame，包含列: date, open, high, low, close, volume, amount。"
            "请返回可直接运行的Python代码。"
        )
        return self.model.invoke(prompt=indicator_desc, system_prompt=system_prompt)
