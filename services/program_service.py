# services/program_service.py
import subprocess
from services.tts_service import TTSService

PROGRAMS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
}


class ProgramService:
    """Launches OS programs by friendly name."""

    def __init__(self, tts: TTSService, program_map: dict = None):
        self._tts = tts
        self._programs = program_map or PROGRAMS

    def open(self, name: str) -> None:
        path = self._programs.get(name.lower())
        if not path:
            self._tts.speak(f"I don't know how to open {name}.")
            return
        try:
            subprocess.Popen(path)
            self._tts.speak(f"Opening {name}.")
        except Exception as e:
            self._tts.speak(f"Couldn't open {name}.")
            print(f"[ProgramService ERROR] {e}")
