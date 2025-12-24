"""
请求与响应数据结构
"""

from pydantic import BaseModel

class CodeGenRequest(BaseModel):
    indicator_desc: str

class CodeGenResponse(BaseModel):
    code: str
