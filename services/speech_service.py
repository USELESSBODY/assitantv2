# services/speech_service.py
from typing import Optional
import speech_recognition as sr
from services.tts_service import TTSService


class SpeechService:
    """Listens to the microphone and returns transcribed text."""

    def __init__(self, tts: TTSService):
        self._recognizer = sr.Recognizer()
        self._tts = tts

    def listen(self) -> Optional[str]:
        with sr.Microphone() as source:
            print("Listening...")
            audio = self._recognizer.listen(source)
        try:
            text = self._recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            self._tts.speak("I'm sorry, I didn't understand.")
        except sr.RequestError:
            self._tts.speak("Speech recognition service is unavailable.")
        return None
