from fastapi import FastAPI

from app.llm_service import generate_text
from app.schemas import GenerateRequest, GenerateResponse


app = FastAPI(title="FastAPI LLM Backend")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):
    result = generate_text(
        prompt=request.prompt,
        temperature=request.temperature,
    )

    return GenerateResponse(**result)

