from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base


class SubjectStatus(Base):
    __tablename__ = "subject_status"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    is_finalized = Column(Boolean, default=False)