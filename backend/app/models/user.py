from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)  # student / teacher / admin

    parent_email = Column(String, nullable=True) # Parent mail to send result

    class_id = Column(Integer, ForeignKey("classrooms.id"), nullable=True) # Classroom association for students