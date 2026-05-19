from sqlalchemy import Column, Integer, String, Float
from app.db.database import Base

class ModelAnswer(Base):
    __tablename__ = "model_answers"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    question = Column(String)  # Q1, Q2
    answer_text = Column(String)
    max_marks = Column(Float)