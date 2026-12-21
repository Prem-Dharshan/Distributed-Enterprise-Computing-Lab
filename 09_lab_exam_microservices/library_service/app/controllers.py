from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from library_service.app.database import get_db
from library_service.app.schemas import BookCreate, BookResponse
from library_service.app.services import (
    create_book as create_book_service,
    get_book_by_id as get_book_by_id_service,
    get_all_books as get_all_books_service,
    update_book_service,
    delete_book_service
)

router = APIRouter()

@router.post("/books/", response_model=BookResponse)
def create_book_route(
    user_id: int,
    book: BookCreate,
    db: Session = Depends(get_db)
):
    return create_book_service(db, book, user_id)


@router.get("/books/{book_id}", response_model=BookResponse)
def get_book_route(book_id: int, db: Session = Depends(get_db)):
    return get_book_by_id_service(db, book_id)


@router.get("/books/", response_model=list[BookResponse])
def get_all_books_route(db: Session = Depends(get_db)):
    return get_all_books_service(db)


@router.put("/books/{book_id}", response_model=BookResponse)
def update_book_route(
    book_id: int,
    book: BookCreate,
    db: Session = Depends(get_db)
):
    return update_book_service(db, book, book_id)


@router.delete("/books/{book_id}", response_model=BookResponse)
def delete_book_route(
    book_id: int,
    db: Session = Depends(get_db)
):
    return delete_book_service(db, book_id)
