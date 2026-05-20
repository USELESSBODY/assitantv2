# Assistant – Refactored

## Design Patterns Applied

### 1. Repository Pattern (`repositories/memory_repository.py`)
All reads and writes to `memory.json` go through `MemoryRepository`.  
No other file ever opens the JSON directly.  
Benefits: easy to swap the storage backend (e.g. SQLite) without touching the rest of the app.

### 2. Factory Pattern (`factories/assistant_factory.py`)
`AssistantFactory.create_handlers()` is the single place that instantiates every
dependency (repo, tts, speech, search, music, programs) and assembles the handler chain.  
`main.py` and `api.py` call the factory and never `import` concrete service classes.

### 3. Handler Chain / Command Pattern (`handlers/intent_handlers.py`)
Each intent is an isolated class that implements `BaseHandler`:
```
can_handle(text) -> bool   # does this handler own this command?
handle(text)     -> bool   # execute; return False to stop the loop
```
The chain is evaluated top-to-bottom; the first matching handler runs.  
Adding a new intent = adding one new class + one line in the factory.

---

## Project Structure

```
assistant_refactored/
├── main.py                          ← entry point (voice loop)
├── api.py                           ← Flask REST API
├── models/
│   └── __init__.py                  ← Person, LearnedResponse, SearchResult
├── repositories/
│   └── memory_repository.py         ← all JSON file access
├── services/
│   ├── tts_service.py
│   ├── speech_service.py
│   ├── search_service.py
│   ├── music_service.py
│   └── program_service.py
├── handlers/
│   ├── base_handler.py              ← abstract interface
│   └── intent_handlers.py           ← one class per intent
└── factories/
    └── assistant_factory.py         ← wires everything together
```

## Running

```bash
# voice mode
python main.py

# API mode
python api.py
# POST http://localhost:5000/run-assistant
# Body: { "text": "search python tutorials" }
```
