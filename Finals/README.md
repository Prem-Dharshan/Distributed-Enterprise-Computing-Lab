# Finals

Final-exam microservices for **20XW68 Distributed Enterprise Computing Lab**: an auth service and a library service (FastAPI + SQLite), plus Groq and Hugging Face LLM helper scripts.

## Setup

```bash
cd Finals
python -m venv .venv && source .venv/bin/activate
pip install -r auth_service/requirements.txt python-dotenv groq requests
cp .env.example .env      # then fill in your own keys
./start.sh                # starts the auth and library services
```

`.env` keys (used only by the scripts in `llms/`):

| Variable | Used by |
|---|---|
| `GROQ_API_KEY` | `llms/groq_chat.py`, `llms/groq_client.ipynb` |
| `HF_API_TOKEN` | `llms/hf.py` |

`.env` is git-ignored; never commit real keys. SQLite databases are created at runtime.
