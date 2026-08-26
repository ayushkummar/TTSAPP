# Backend

This directory contains the backend FastAPI service for the project.

Setup

- Create and activate a Python virtualenv in `backend/.venv` (the repo includes one in this workspace).
- Install dependencies:

```powershell
backend\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
```

Environment

Copy `backend/.env.example` to `backend/.env` or set environment variables directly. Required/optional vars:

- `ELEVENLABS_API_KEY` — ElevenLabs API key (do not commit)
- `ELEVENLABS_VOICE_ID` — Voice id to use
- `RUN_TTS_INTEGRATION` — Set to `1` to run heavy TTS integration test `test_tts.py`

Run

```powershell
# Activate venv
backend\.venv\Scripts\Activate.ps1
# Run the app
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
