# repositories/memory_repository.py
import json
import os
from typing import Optional
from models import Person, LearnedResponse


class MemoryRepository:
    """
    Repository Pattern: single place that owns all reads/writes
    to the memory.json file. The rest of the app never touches
    the file directly.
    """

    def __init__(self, filepath: str = "memory.json"):
        self._filepath = filepath
        self._data: dict = self._load()

    # ── private ──────────────────────────────────────────────

    def _load(self) -> dict:
        if os.path.exists(self._filepath):
            try:
                with open(self._filepath, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                print("[MemoryRepository] Corrupted memory file – starting fresh.")
        return {}

    def _save(self) -> None:
        with open(self._filepath, "w") as f:
            json.dump(self._data, f, indent=2)

    # ── People ────────────────────────────────────────────────

    def get_person(self, name: str) -> Optional[Person]:
        key = f"person:{name.lower()}"
        record = self._data.get(key)
        if record:
            return Person(name=name, age=record["age"])
        return None

    def save_person(self, person: Person) -> None:
        key = f"person:{person.name.lower()}"
        self._data[key] = {"age": person.age}
        self._save()

    def delete_person(self, name: str) -> bool:
        key = f"person:{name.lower()}"
        if key in self._data:
            del self._data[key]
            self._save()
            return True
        return False

    # ── Learned responses ─────────────────────────────────────

    def get_response(self, phrase: str) -> Optional[LearnedResponse]:
        key = f"response:{phrase.lower()}"
        record = self._data.get(key)
        if record:
            return LearnedResponse(phrase=phrase, response=record["response"])
        return None

    def save_response(self, learned: LearnedResponse) -> None:
        key = f"response:{learned.phrase.lower()}"
        self._data[key] = {"response": learned.response}
        self._save()
