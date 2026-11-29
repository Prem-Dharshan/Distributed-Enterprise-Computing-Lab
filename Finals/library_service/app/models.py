from sqlalchemy import Column, Date, Integer, String
from library_service.app.database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    author = Column(String)
    category = Column(String)
    isbn = Column(String, unique=True, index=True)
    published_date = Column(Date)
    