from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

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

GROQ_API_KEY = os.environ["GROQ_API_KEY"]

client = Groq(api_key=GROQ_API_KEY)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

with open("groq_text_response.md", "w", encoding="utf-8") as f:
    f.write(response.choices[0].message.content)

print("Response saved to 'groq_text_response.txt'")
