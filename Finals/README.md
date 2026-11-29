# Finals

Final-exam microservices for **20XW68 Distributed Enterprise Computing Lab**: an auth service and a library service (FastAPI + SQLite), plus Groq and Hugging Face LLM helper scripts.

## Setup

```bash
cd Finals
python -m venv .venv && source .venv/bin/activate
pip install fastapi uvicorn sqlalchemy groq requests python-dotenv
cp .env.example .env      # then fill in your own keys
```

`.env` is git-ignored. Never commit it.

| Variable | Used by | Get it from |
|---|---|---|
| `GROQ_API_KEY` | `llms/groq_chat.py`, `llms/groq_client.ipynb` | https://console.groq.com/keys |
| `HF_API_TOKEN` | `llms/hf.py` | https://huggingface.co/settings/tokens |

## Run

```bash
bash start.sh
```

SQLite databases are created at runtime and are not committed.
