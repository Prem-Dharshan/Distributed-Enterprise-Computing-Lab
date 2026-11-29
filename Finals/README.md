# Finals

Final-exam microservices for **20XW68 Distributed Enterprise Computing Lab**: an auth service and a library service (FastAPI + SQLite), plus Groq/Hugging Face LLM helper scripts.

- Run with `start.sh`. SQLite databases are created at runtime and are not committed.
- The LLM scripts read the key from the `GROQ_API_KEY` and `HF_API_TOKEN` environment variables.
