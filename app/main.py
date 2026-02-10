from __future__ import annotations

import os
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from app.services.kore_api import KOREClient
from app.services.llm_orchestrator import KOREAssistantOrchestrator
from app.services.voice import VoiceService


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    account_id: str | None = None


class SIMActionRequest(BaseModel):
    account_id: str
    sim_id: str


class UsageRequest(BaseModel):
    account_id: str
    sim_id: str


app = FastAPI(title="KORE IoT Assistant", version="0.1.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

kore_client = KOREClient(
    base_url=os.getenv("KORE_API_BASE_URL", "https://api.korewireless.com"),
    token=os.getenv("KORE_API_TOKEN", "demo-token"),
)
voice_service = VoiceService()
orchestrator = KOREAssistantOrchestrator(kore_client=kore_client)


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> Any:
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/chat")
def chat(req: ChatRequest) -> dict[str, Any]:
    response = orchestrator.answer(req.message, req.account_id)
    return {"answer": response}


@app.post("/api/voice/transcribe")
def transcribe(audio_base64: str) -> dict[str, str]:
    text = voice_service.transcribe(audio_base64)
    return {"text": text}


@app.post("/api/voice/speak")
def speak(text: str) -> dict[str, str]:
    audio = voice_service.speak(text)
    return {"audio_base64": audio}


@app.post("/api/sims/activate")
def activate_sim(req: SIMActionRequest) -> dict[str, Any]:
    try:
        return kore_client.activate_sim(req.account_id, req.sim_id)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/sims/deactivate")
def deactivate_sim(req: SIMActionRequest) -> dict[str, Any]:
    try:
        return kore_client.deactivate_sim(req.account_id, req.sim_id)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@app.post("/api/sims/usage")
def sim_usage(req: UsageRequest) -> dict[str, Any]:
    try:
        return kore_client.get_usage(req.account_id, req.sim_id)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
