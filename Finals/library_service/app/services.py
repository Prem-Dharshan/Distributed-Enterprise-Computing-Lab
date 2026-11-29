from fastapi import HTTPException
from sqlalchemy.orm import Session
from library_service.app.models import Book
from library_service.app.schemas import BookCreate
import requests

def verify_admin_user(user_id: int):
    if not user_id:
        raise HTTPException(403, detail="User not authenticated")

    try:
        response = requests.get("http://localhost:8010/auth/me", params={"user_id": user_id})
    except requests.RequestException:
        raise HTTPException(500, detail="Auth service unreachable")

    if response.status_code != 200:
        raise HTTPException(403, detail="User not authenticated")

    data = response.json()
    if not data.get("is_admin", False):
        raise HTTPException(403, detail="Admin access required")
    
    return data


def create_book(db: Session, book: BookCreate, user_id: int) -> Book:
    verify_admin_user(user_id)

    if db.query(Book).filter(Book.isbn == book.isbn).first():
        raise HTTPException(400, detail="Book with this ISBN already exists")

    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def get_book_by_id(db: Session, book_id: int) -> Book:


    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(404, detail="Book not found")
    return book


def get_all_books(db: Session) -> list[Book]:
    return db.query(Book).all()


def update_book_service(db: Session, book: BookCreate, book_id: int) -> Book:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(404, detail="Book not found")

    for key, value in book.model_dump().items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book_service(db: Session, book_id: int) -> Book:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(404, detail="Book not found")

    db.delete(db_book)
    db.commit()
    return db_book
