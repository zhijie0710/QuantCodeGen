from fastapi import FastAPI
from pydantic import BaseModel
from backend.agent import IndicatorAgent

app = FastAPI()
agent = IndicatorAgent()

class CodeGenRequest(BaseModel):
    indicator_desc: str

class CodeGenResponse(BaseModel):
    code: str

@app.post("/generate_code", response_model=CodeGenResponse)
def generate_code(req: CodeGenRequest):
    """
    接收指标描述，返回Python代码
    """
    code = agent.generate_code(req.indicator_desc)
    return {"code": code}
