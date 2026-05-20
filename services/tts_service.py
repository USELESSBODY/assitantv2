# services/tts_service.py
import pyttsx3


class TTSService:
    """Wraps pyttsx3 so the engine is re-used instead of re-created on every call."""

    def __init__(self):
        self._engine = pyttsx3.init()

    def speak(self, text: str) -> None:
        self._engine.say(text)
        self._engine.runAndWait()
