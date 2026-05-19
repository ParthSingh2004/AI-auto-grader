from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.submission import Submission
from app.models.marks import Marks
from app.services.analytics_service import AnalyticsService

router = APIRouter()
analytics = AnalyticsService()


# =========================================================
# GET STUDENT RESULT (FULL REPORT CARD)
# =========================================================
@router.get("/results")
def get_results(student_id: int, db: Session = Depends(get_db)):

    submissions = db.query(Submission).filter(
        Submission.student_id == student_id,
        Submission.status == "approved"
    ).all()

    if not submissions:
        raise HTTPException(status_code=404, detail="No approved results found")

    subject_data = []
    detailed_results = []

    # =========================================================
    # LOOP THROUGH SUBJECTS
    # =========================================================
    for sub in submissions:

        marks = db.query(Marks).filter(
            Marks.submission_id == sub.id
        ).all()

        total = 0
        question_details = []

        for m in marks:
            final = m.teacher_marks if m.teacher_marks is not None else m.ai_marks
            total += final

            question_details.append({
                "question": m.question,
                "marks": final,
                "teacher_reasoning": m.reasoning
            })

        subject_data.append({
            "subject": sub.subject,
            "marks": total,
            "max_marks": len(marks) * 10
        })

        detailed_results.append({
            "submission_id": sub.id,
            "subject": sub.subject,
            "total_marks": round(total, 2),
            "questions": question_details
        })

    # =========================================================
    # ANALYTICS (TOTAL + PERCENTAGE)
    # =========================================================
    summary = analytics.calculate_student_result(subject_data)

    # =========================================================
    # FINAL RESPONSE
    # =========================================================
    return {
        "summary": summary,
        "subjects": detailed_results
    }