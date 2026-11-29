# 🛡️ Auth Service

A lightweight authentication microservice built with FastAPI and SQLite.  
It supports:

- ✅ User signup (with age check)
- ✅ User schema validation
- ✅ SQLite database
- ✅ Clean MVC-style project structure

---

## 🧾 Features

- `POST /auth/signup` – Register a new user
- `GET /auth/me?user_id=` – Retrieve user details
- Custom age restriction: must be 18+  
- No JWT/Token-based auth — just `user_id` lookup

---

## 📁 Project Structure

```
auth_service/
├── app/
│   ├── models.py         # SQLAlchemy DB models
│   ├── schemas.py        # Pydantic request/response schemas
│   ├── services.py       # Business logic
│   ├── controllers.py    # FastAPI routes
│   ├── database.py       # DB engine + session
│   └── main.py           # FastAPI app entrypoint
```

---

## 🚀 Running the Server

### Step 1: Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy
```

Or from `requirements.txt` (if provided):

```bash
pip install -r requirements.txt
```

---

### Step 2: Run the app

From the root of your project (`Finals/`):

```bash
python -m auth_service.app.main
```

Or directly:

```bash
uvicorn auth_service.app.main:app --reload
```

---

## 📬 Test the API

Visit Swagger docs:

```
http://localhost:8000/docs
```

Example JSON for `/auth/signup`:

```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "dob": "2000-01-01T00:00:00"
}
```

---

## 💾 Database

- SQLite database file will be auto-created as `user.db`
- No setup needed

---
