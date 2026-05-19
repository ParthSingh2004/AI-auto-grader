import os
from fastapi import APIRouter, UploadFile, File, Depends, Form
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.submission import Submission
from app.models.marks import Marks

from app.services.parser_service import ParserService
from app.services.grading import GradingService
from app.services.feedback import FeedbackService
from app.models.model_answer import ModelAnswer

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

parser = ParserService()
grader = GradingService()
feedback_service = FeedbackService()


@router.post("/")
async def upload_file(
    student_id: int = Form(...),
    subject: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # ✅ Parse student answers
    student_answers = parser.parse(file_path)

    # Given: model answers replaced with DB 
    model_entries = db.query(ModelAnswer).filter(ModelAnswer.subject == subject).all()

    model_answers = {m.question: m.answer_text for m in model_entries}

    submission = Submission(
        student_id=student_id,
        subject=subject,
        file_path=file_path,
        status="pending_teacher"
    )

    db.add(submission)
    db.commit()
    db.refresh(submission)

    total_marks = 0

    # 🔥 QUESTION-WISE GRADING
    for q, student_ans in student_answers.items():

        model_ans = model_answers.get(q, "")

        if not student_ans.strip():
            score = 0
            feedback = "No answer provided."
        else:
            result = grader.grade(student_ans, model_ans)
            score = result["final_score"]
            feedback = feedback_service.generate(result)

        total_marks += score

        mark_entry = Marks(
            submission_id=submission.id,
            question=q,
            ai_marks=score,
            feedback=feedback
        )

        db.add(mark_entry)

    db.commit()

    return {
        "message": "Evaluated successfully",
        "total_marks": round(total_marks, 2),
        "questions_evaluated": len(student_answers)
    }