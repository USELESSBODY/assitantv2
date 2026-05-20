# models/__init__.py
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Person:
    name: str
    age: int


@dataclass
class LearnedResponse:
    phrase: str
    response: str


@dataclass
class SearchResult:
    title: str
    snippet: str
    url: str
