from __future__ import annotations

from app.services.kore_api import KOREClient

SYSTEM_PROMPT = """You are a KORE IoT support assistant.
Rules:
1. Focus on KORE IoT and docs from docs.korewireless.com.
2. If the request asks for account actions, mention relevant API action.
3. Be concise and operationally safe.
"""


class KOREAssistantOrchestrator:
    def __init__(self, kore_client: KOREClient) -> None:
        self.kore_client = kore_client

    def answer(self, message: str, account_id: str | None = None) -> str:
        # Placeholder orchestration logic.
        msg = message.lower()
        if "activate" in msg and "sim" in msg and account_id:
            return (
                "I can activate a SIM for this account with `/api/sims/activate`. "
                "Provide the SIM ID to proceed."
            )
        if "usage" in msg and account_id:
            return (
                "I can retrieve usage from `/api/sims/usage` once you provide the SIM ID."
            )
        return (
            "I can help with KORE IoT questions using docs.korewireless.com context, "
            "and can execute SIM actions through connected account APIs."
        )
