# factories/assistant_factory.py
from typing import List

from repositories import MemoryRepository
from services import (
    TTSService, SpeechService, SearchService, MusicService, ProgramService
)
from handlers import (
    BaseHandler,
    AddPersonHandler,
    GetPersonHandler,
    DeletePersonHandler,
    SearchHandler,
    MusicHandler,
    OpenProgramHandler,
    ShutdownHandler,
    LearnedResponseHandler,
)


class AssistantFactory:
    """
    Factory Pattern: one place that knows how to build every
    dependency and the ordered handler chain.
    main.py only calls AssistantFactory.create_handlers().
    """

    @staticmethod
    def create_handlers(memory_file: str = "memory.json") -> List[BaseHandler]:
        # -- infrastructure
        repo = MemoryRepository(memory_file)
        tts = TTSService()
        speech = SpeechService(tts)
        search = SearchService()
        music = MusicService(tts)
        program = ProgramService(tts)

        # -- ordered handler chain (first match wins; LearnedResponse is catch-all)
        return [
            AddPersonHandler(repo, tts, speech),
            GetPersonHandler(repo, tts),
            DeletePersonHandler(repo, tts),
            SearchHandler(search, tts, speech),
            MusicHandler(music, tts),
            OpenProgramHandler(program),
            ShutdownHandler(tts),
            LearnedResponseHandler(repo, tts, speech),  # must be last
        ]
