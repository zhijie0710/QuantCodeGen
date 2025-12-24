from huggingface_hub import InferenceClient
from backend.config import HF_TOKEN, MODEL_NAME, TEMPERATURE, MAX_TOKENS

class HFChatModel:
    """
    HuggingFace LLM 封装，ChatOpenAI风格接口
    """
    def __init__(self, model_name=MODEL_NAME, temperature=TEMPERATURE):
        self.client = InferenceClient(model_name, token=HF_TOKEN)
        self.temperature = temperature

    def invoke(self, prompt, system_prompt=None, max_tokens=MAX_TOKENS):
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        try:
            response = self.client.chat_completion(
                messages=messages,
                max_tokens=max_tokens,
                temperature=self.temperature
            )
            return response.choices[0].message["content"]
        except Exception as e:
            print("HF LLM 调用失败:", e)
            return f"[Error] {e}"
