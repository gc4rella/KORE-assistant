# KORE IoT Voice Assistant (MVP)

This repository contains a starter web application for a KORE-focused AI assistant with:

- **KORE domain specialization** (questions grounded to `docs.korewireless.com`)
- **Voice interfaces** (speech-to-text and text-to-speech integration points)
- **Account actions** over API (activate/deactivate SIM, usage checks)

## Architecture

- `app/main.py` - FastAPI app and HTTP routes
- `app/services/kore_api.py` - KORE API client wrapper
- `app/services/llm_orchestrator.py` - assistant orchestration logic
- `app/services/voice.py` - voice adapter placeholders
- `app/templates/index.html` - web client

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Then open `http://localhost:8000`.

## Production next steps

1. Replace placeholder orchestration with an LLM agent using tool-calling and RAG over docs.korewireless.com.
2. Add auth (OIDC/JWT) and account scoping for API actions.
3. Replace `VoiceService` placeholders with Whisper/Deepgram (STT) and ElevenLabs/Azure Neural TTS.
4. Add observability (structured logs, traces), policy checks, and audit trails for SIM operations.

## License

This project is available under the [MIT License](LICENSE).
