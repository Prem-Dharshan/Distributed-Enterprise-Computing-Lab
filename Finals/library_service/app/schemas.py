from datetime import date
from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    category: str
    isbn: str
    published_date: date

    class Config:
        from_attributes = True

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    category: str
    isbn: str
    published_date: date

    class Config:
        from_attributes = True
