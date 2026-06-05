from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=3)
    temperature: float = Field(default=0.3, ge=0, le=1)


class GenerateResponse(BaseModel):
    text: str
    model: str
    used_llm: bool

