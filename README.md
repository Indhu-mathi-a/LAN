# IntraSocial - LAN-Based Internal Social Media Platform

IntraSocial is a self-hosted, LAN-based internal social network and encrypted communication platform built with Python, FastAPI, SQLite, and Streamlit.

## Architecture & Python Concepts
- **OOP Domain Models** (`intrasocial/models/entities.py`): `BaseEntity` abstract base class, `User`, `Post`, `Comment`, and `Message`.
- **Security & Decorators** (`intrasocial/security/`):
  - `@require_auth`, `@require_role`, `@require_owner_or_role`, and `@audit_log` decorators.
  - Password hashing via `PBKDF2-HMAC-SHA256` (310,000 iterations) and JWT session tokens.
  - End-to-End Encrypted Direct Messages using **X25519** key exchange + **HKDF-SHA256** + **AES-256-GCM** with authenticated metadata.
- **Generators** (`intrasocial/core/feed.py`): Lazy `stream_posts`, `iter_feed_pages`, `get_feed_page`, and `stream_conversation` generators using bounded SQLite chunks.
- **Async I/O** (`intrasocial/services/async_client.py`): Concurrent dashboard loading via `asyncio.gather` + `httpx.AsyncClient` and non-blocking outbound webhook dispatch.
- **REST API** (`intrasocial/api/main.py`): Versioned FastAPI endpoints (`/api/v1/...`) for auth, directory profiles, posts, comments, E2EE messages, and external LAN integrations.
- **Streamlit Web UI** (`intrasocial/ui/app.py`): Clean, emoji-free, mobile-friendly interface bound to `0.0.0.0:8501` for desktop and smartphone access on the same LAN.

## Running Commands

### 1. Install dependencies (one-time)
```powershell
pip install -r requirements.txt
```

### 2. Run the entire platform (Single Command)
```powershell
python run.py
```
This starts both:
- **Web Interface**: `http://127.0.0.1:8501` (and `http://<YOUR-LAN-IP>:8501` for other LAN devices)
- **REST API + Swagger Docs**: `http://<YOUR-LAN-IP>:8000/docs`

### 3. Run API and UI separately (Optional)
Terminal 1 (FastAPI REST API):
```powershell
uvicorn intrasocial.api.main:app --host 0.0.0.0 --port 8000
```
Terminal 2 (Streamlit UI):
```powershell
streamlit run intrasocial/ui/app.py --server.address 0.0.0.0 --server.port 8501
```

### 4. Run Automated Tests
```powershell
pytest -v
```
