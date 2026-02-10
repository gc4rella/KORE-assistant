from __future__ import annotations

import base64


class VoiceService:
    def transcribe(self, audio_base64: str) -> str:
        if not audio_base64:
            return ""
        return "Transcription placeholder: connect Whisper/Deepgram for production speech-to-text."

    def speak(self, text: str) -> str:
        # Placeholder: returns base64-encoded text bytes.
        return base64.b64encode(text.encode("utf-8")).decode("utf-8")
