from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base


class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    # teacher_id = Column(Integer, ForeignKey("users.id")) : Not required since classroom is made