from sqlalchemy import Column, Integer, String, ForeignKey, Float
from app.db.database import Base

class Marks(Base):
    __tablename__ = "marks"

    id = Column(Integer, primary_key=True, index=True)
    submission_id = Column(Integer, ForeignKey("submissions.id"))
    question = Column(String)  # Q1, Q2...
    ai_marks = Column(Float)
    teacher_marks = Column(Float, nullable=True)
    reasoning = Column(String, nullable=True)
    feedback = Column(String)