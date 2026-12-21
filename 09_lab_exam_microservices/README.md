# Lab exam: microservices (FastAPI)

Two FastAPI microservices with SQLite, an auth service and a library service, plus scripts that call LLM APIs (Groq, Hugging Face).

## Files

- [`auth_service/`](auth_service/): sign-up (18+ only) and user lookup; has its own [`README.md`](auth_service/README.md)
- [`library_service/`](library_service/): library service
- [`llms/`](llms/): `groq_chat.py`, `groq_client.ipynb` and `hf.py`: LLM API helpers
- [`start.sh`](start.sh): starts both services
- [`.env.example`](.env.example): `GROQ_API_KEY` and `HF_API_TOKEN`, without values

## Run

- `python -m venv .venv && source .venv/bin/activate`
- `pip install -r auth_service/requirements.txt python-dotenv groq requests`
- `cp .env.example .env` and fill in your own keys (only the `llms/` scripts need them)
- `./start.sh` starts the auth and library services. SQLite databases are created at run time.
