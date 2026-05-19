from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    # subject = Column(String) not needed after class creation, can be derived from class_id
    file_path = Column(String)

    #  Correct workflow states
    status = Column(String, default="pending_teacher")
    # pending_teacher → approved

    class_id = Column(Integer, ForeignKey("classrooms.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id")) # updated teacher logic to classroom, but keeping subject_id for easier querying and future flexibility