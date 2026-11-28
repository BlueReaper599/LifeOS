from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="LifeOS API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CaptureRequest(BaseModel):
    text: str


class CaptureResponse(BaseModel):
    status: str
    text: str



@app.get("/health")
def health_check():
    return {"status": "ok", "app": "LifeOS"}


@app.post("/api/v1/capture/text", response_model=CaptureResponse)
def capture_text(payload: CaptureRequest):
    return {
        "status": "received",
        "text": payload.text,
    }