from sqlalchemy import Boolean, Column, Integer, String, Date
from auth_service.app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    dob = Column(Date)
    is_active = Column(Integer, default=1)
    is_admin = Column(Boolean, default=False)
    