import requests

prompt = """
I want to build a microservice in FastAPI in a very lightweight way:

Use only:
- FastAPI
- SQLAlchemy with SQLite
- Pydantic
- No `.env` or config files — hardcode values

Structure it like this:

project/
├── app/
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # DB logic
│   ├── controllers/     # API endpoints
│   └── database.py      # SessionLocal + engine
├── main.py              # FastAPI app + router include
├── requirements.txt

Make a sample microservice (e.g., `/users`) with:
- User model: id, name, email
- Full CRUD via REST
- SQLite DB (`sqlite:///./db.sqlite3`)

Keep it super clean, minimal, and easy to run locally with `uvicorn main:app --reload`

The response must conatin the full code of the project, including all files and folders.
"""

import os
from dotenv import load_dotenv

load_dotenv()
YOUR_HF_API_TOKEN = os.environ["HF_API_TOKEN"]

API_URL = "https://api-inference.huggingface.co/models/meta-llama/Meta-Llama-3-8B-Instruct"
headers = {"Authorization": f"Bearer {YOUR_HF_API_TOKEN}"}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

output = query({"inputs": prompt})

if isinstance(output, list) and "generated_text" in output[0]:
    with open("hf_text_response.md", "w", encoding="utf-8") as f:
        f.write(output[0]["generated_text"])

print("Response saved to hf_text_response.txt")
