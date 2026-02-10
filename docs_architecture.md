# Implementation Blueprint: Fully Capable KORE IoT AI Agent

## Core capabilities
- Conversational assistant specialized in KORE IoT support topics.
- Voice input/output for natural user interaction.
- Secure account-linked actions for SIM lifecycle and usage operations.

## Suggested stack
- **Frontend**: React/Next.js or lightweight server-rendered UI.
- **Backend**: FastAPI with async workers.
- **LLM**: GPT-class model with tool-calling support.
- **RAG**: Index content from docs.korewireless.com in a vector DB.
- **STT**: Whisper or Deepgram.
- **TTS**: ElevenLabs, Azure Neural TTS, or Polly NTTS.
- **Security**: OAuth2/OIDC + role-based authorization.

## Tooling model
Agent tools:
1. `search_kore_docs(query)`
2. `activate_sim(account_id, sim_id)`
3. `deactivate_sim(account_id, sim_id)`
4. `get_sim_usage(account_id, sim_id)`
5. `get_sim_network(account_id, sim_id)`

## Safety and governance
- Confirm destructive actions (e.g., deactivation) before execution.
- Enforce tenant/account isolation from user identity claims.
- Store immutable audit logs for all API-triggered actions.

## Delivery phases
1. **MVP**: Chat + SIM APIs + docs Q&A fallback.
2. **Voice release**: Browser mic capture + STT/TTS live turn-taking.
3. **Production hardening**: SSO, rate limits, retries, monitoring, red-team testing.
