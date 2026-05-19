from sqlalchemy import Column, Integer, String
from app.db.database import Base


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)  # e.g. "Class A"