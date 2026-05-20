# handlers/intent_handlers.py
from handlers.base_handler import BaseHandler
from models import Person, LearnedResponse
from repositories import MemoryRepository
from services import (
    TTSService, SpeechService, SearchService, MusicService, ProgramService
)


class AddPersonHandler(BaseHandler):
    def __init__(self, repo: MemoryRepository, tts: TTSService, speech: SpeechService):
        self._repo = repo
        self._tts = tts
        self._speech = speech

    def can_handle(self, text: str) -> bool:
        return "new id" in text

    def handle(self, text: str) -> bool:
        self._tts.speak("What is the name?")
        name = self._speech.listen()
        if not name:
            return True
        self._tts.speak(f"What is {name}'s age?")
        age_str = self._speech.listen()
        if not age_str:
            return True
        try:
            person = Person(name=name.strip(), age=int(age_str.strip()))
            self._repo.save_person(person)
            self._tts.speak(f"Added {person.name} with age {person.age}.")
        except ValueError:
            self._tts.speak("Invalid age.")
        return True


class GetPersonHandler(BaseHandler):
    def __init__(self, repo: MemoryRepository, tts: TTSService):
        self._repo = repo
        self._tts = tts

    def can_handle(self, text: str) -> bool:
        return "tell me about" in text or "who is" in text

    def handle(self, text: str) -> bool:
        name = text.replace("tell me about", "").replace("who is", "").strip()
        person = self._repo.get_person(name)
        if person:
            self._tts.speak(f"{person.name} is {person.age} years old.")
        else:
            self._tts.speak(f"I don't know about {name}.")
        return True


class DeletePersonHandler(BaseHandler):
    def __init__(self, repo: MemoryRepository, tts: TTSService):
        self._repo = repo
        self._tts = tts

    def can_handle(self, text: str) -> bool:
        return "delete id" in text

    def handle(self, text: str) -> bool:
        name = text.replace("delete id", "").strip()
        if self._repo.delete_person(name):
            self._tts.speak(f"{name} deleted.")
        else:
            self._tts.speak(f"No record for {name}.")
        return True


class SearchHandler(BaseHandler):
    def __init__(self, search: SearchService, tts: TTSService, speech: SpeechService):
        self._search = search
        self._tts = tts
        self._speech = speech

    def can_handle(self, text: str) -> bool:
        return "search" in text or "google" in text

    def handle(self, text: str) -> bool:
        query = text.replace("search", "").replace("google", "").strip()
        if not query:
            self._tts.speak("What should I search?")
            return True
        results = self._search.search(query)
        lines = [f"- {r.title}\n  {r.snippet}\n  {r.url}" for r in results[:3]]
        output = "Here are the top results:\n" + "\n\n".join(lines)
        print(output)
        self._tts.speak(output)
        return True


class MusicHandler(BaseHandler):
    def __init__(self, music: MusicService, tts: TTSService):
        self._music = music
        self._tts = tts

    def can_handle(self, text: str) -> bool:
        return "play music" in text or "play song" in text

    def handle(self, text: str) -> bool:
        song = text.replace("play music", "").replace("play song", "").strip()
        if song:
            self._tts.speak(f"Playing {song}.")
            self._music.play(song)
        else:
            self._tts.speak("Which song?")
        return True


class OpenProgramHandler(BaseHandler):
    def __init__(self, program: ProgramService):
        self._program = program

    def can_handle(self, text: str) -> bool:
        return text.startswith("open ")

    def handle(self, text: str) -> bool:
        name = text.replace("open ", "").strip()
        self._program.open(name)
        return True


class ShutdownHandler(BaseHandler):
    def __init__(self, tts: TTSService):
        self._tts = tts

    def can_handle(self, text: str) -> bool:
        return "turn off" in text

    def handle(self, text: str) -> bool:
        self._tts.speak("Goodbye!")
        return False  # signals main loop to stop


class LearnedResponseHandler(BaseHandler):
    """Fallback: checks learned responses, offers to learn new ones."""

    def __init__(self, repo: MemoryRepository, tts: TTSService, speech: SpeechService):
        self._repo = repo
        self._tts = tts
        self._speech = speech

    def can_handle(self, text: str) -> bool:
        return True  # catch-all – always last in the chain

    def handle(self, text: str) -> bool:
        learned = self._repo.get_response(text)
        if learned:
            self._tts.speak(learned.response)
            return True
        self._tts.speak("I don't know this phrase. Should I learn it?")
        answer = self._speech.listen()
        if answer and "yes" in answer.lower():
            self._tts.speak("What should I reply?")
            new_resp = self._speech.listen()
            if new_resp:
                self._repo.save_response(LearnedResponse(phrase=text, response=new_resp))
                self._tts.speak("Got it.")
        else:
            self._tts.speak("Okay.")
        return True
