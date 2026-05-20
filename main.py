# main.py
import sys
import time
import threading

from factories import AssistantFactory
from services import SpeechService, TTSService


def _emoji_spinner():
    """Animated emoji in the terminal while the assistant runs."""
    emojis = ["+_+", "(•_•)", "(◕‿◕)", "(¬‿¬)", "(•̀ᴗ•́)", "(´｡• ᵕ •｡`)", "(｀∀´)"]
    while True:
        for emoji in emojis:
            sys.stdout.write("\r" + emoji + "  ")
            sys.stdout.flush()
            time.sleep(0.5)


def main():
    threading.Thread(target=_emoji_spinner, daemon=True).start()

    # Factory builds and wires all dependencies
    handlers = AssistantFactory.create_handlers()

    # We need a speech service to get user input in the loop.
    # TTSService / SpeechService are already inside the handlers,
    # but we create a lightweight pair just for the loop itself.
    tts = TTSService()
    speech = SpeechService(tts)

    running = True
    while running:
        text = speech.listen()
        if not text:
            continue

        lower = text.lower()

        # Walk the handler chain; first match wins
        for handler in handlers:
            if handler.can_handle(lower):
                running = handler.handle(lower)
                break


if __name__ == "__main__":
    main()
