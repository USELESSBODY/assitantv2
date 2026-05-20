# handlers/base_handler.py
from abc import ABC, abstractmethod


class BaseHandler(ABC):
    """Every intent handler implements this interface."""

    @abstractmethod
    def can_handle(self, text: str) -> bool:
        """Return True if this handler should process the given text."""

    @abstractmethod
    def handle(self, text: str) -> bool:
        """
        Process the command.
        Return False to signal the assistant should shut down, True otherwise.
        """
