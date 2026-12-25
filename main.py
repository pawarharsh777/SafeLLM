from fastapi import FastAPI

app = FastAPI(
    title="SafeLLM Gateway",
    description="Guardrails and Evaluation Service for LLM Applications",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to SafeLLM Gateway",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }