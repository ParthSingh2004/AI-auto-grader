import os
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.model_answer import ModelAnswer
from app.models.submission import Submission
from app.models.marks import Marks
from app.models.teaching_assignment import TeachingAssignment
from app.models.subject_status import SubjectStatus

from app.services.parser_service import ParserService
from app.services.dependencies import get_current_user
from app.services.result_service import check_and_send_result

router = APIRouter()

# ---------------------------
# Setup
# ---------------------------
UPLOAD_DIR = "uploads/model_answers"
os.makedirs(UPLOAD_DIR, exist_ok=True)

parser = ParserService()


# =========================================================
# HELPER: TEACHER CHECK
# =========================================================
def check_teacher(user):
    if user.role != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers allowed")


# =========================================================
# 1. Upload Model Answers
# =========================================================
@router.post("/upload-model-answers")
async def upload_model_answers(
    subject: str = Form(...),
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_teacher(current_user)

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Parse file
    parsed_answers = parser.parse(file_path)

    for q, data in parsed_answers.items():
        model = ModelAnswer(
            subject=subject,
            question=q,
            question_text=data.get("question", ""),   
            answer_text=data.get("answer", ""),
            max_marks=10
        )
        db.add(model)

    db.commit()

    return {
        "message": "Model answers uploaded successfully",
        "questions_added": len(parsed_answers)
    }


# =========================================================
# 2. Get Submissions (Assigned Teacher Only)
# =========================================================
@router.get("/submissions")
def get_submissions(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_teacher(current_user)

    assignments = db.query(TeachingAssignment).filter(
        TeachingAssignment.teacher_id == current_user.id
    ).all()

    if not assignments:
        return {"message": "No assigned classes", "data": []}

    result = []

    for a in assignments:

        submissions = db.query(Submission).filter(
            Submission.class_id == a.class_id,
            Submission.subject_id == a.subject_id,
            Submission.status == "pending_teacher"
        ).all()

        for sub in submissions:

            marks = db.query(Marks).filter(
                Marks.submission_id == sub.id
            ).all()

            total_ai = 0
            total_final = 0
            mark_list = []

            for m in marks:
                ai = m.ai_marks or 0
                final = m.teacher_marks if m.teacher_marks is not None else ai

                total_ai += ai
                total_final += final

                mark_list.append({
                    "question": m.question,
                    "ai_marks": ai,
                    "teacher_marks": m.teacher_marks,
                    "final_marks": final,
                    "reasoning": m.reasoning
                })

            result.append({
                "submission_id": sub.id,
                "student_id": sub.student_id,
                "class_id": sub.class_id,
                "subject_id": sub.subject_id,
                "total_ai_marks": round(total_ai, 2),
                "total_final_marks": round(total_final, 2),
                "questions": mark_list
            })

    return {
        "count": len(result),
        "data": result
    }


# =========================================================
# 3. Modify Marks (WITH 20-char rule)
# =========================================================
@router.post("/modify-marks")
def modify_marks(
    submission_id: int,
    question: str,
    new_marks: float,
    reasoning: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_teacher(current_user)

    if len(reasoning.replace(" ", "")) < 20:
        raise HTTPException(
            status_code=400,
            detail="Reasoning must be at least 20 characters"
        )

    mark = db.query(Marks).filter(
        Marks.submission_id == submission_id,
        Marks.question == question
    ).first()

    if not mark:
        raise HTTPException(status_code=404, detail="Mark not found")

    mark.teacher_marks = new_marks
    mark.reasoning = reasoning

    db.commit()

    return {"message": "Marks updated successfully"}


# =========================================================
# 4. Approve Single Submission
# =========================================================
@router.post("/approve")
def approve_submission(
    submission_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_teacher(current_user)

    submission = db.query(Submission).filter(
        Submission.id == submission_id
    ).first()

    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    # Approve
    submission.status = "approved"
    db.commit()

    # Check if ALL submissions for class+subject approved
    all_subs = db.query(Submission).filter(
        Submission.class_id == submission.class_id,
        Submission.subject_id == submission.subject_id
    ).all()

    if all(s.status == "approved" for s in all_subs):

        key = f"{submission.subject_id}_{submission.class_id}"

        subject_status = db.query(SubjectStatus).filter(
            SubjectStatus.subject == key
        ).first()

        if not subject_status:
            subject_status = SubjectStatus(subject=key, is_finalized=True)
            db.add(subject_status)
        else:
            subject_status.is_finalized = True

        db.commit()

        #  Trigger result check for ALL students
        student_ids = set(s.student_id for s in all_subs)

        for sid in student_ids:
            check_and_send_result(sid, db)

    return {"message": "Submission approved successfully"}


# =========================================================
# 5. Approve All (Subject-wise)
# =========================================================
@router.post("/approve-all")
def approve_all(
    subject_id: int,
    class_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_teacher(current_user)

    submissions = db.query(Submission).filter(
        Submission.subject_id == subject_id,
        Submission.class_id == class_id
    ).all()

    for sub in submissions:
        sub.status = "approved"

    db.commit()

    key = f"{subject_id}_{class_id}"

    subject_status = db.query(SubjectStatus).filter(
        SubjectStatus.subject == key
    ).first()

    if not subject_status:
        subject_status = SubjectStatus(subject=key, is_finalized=True)
        db.add(subject_status)
    else:
        subject_status.is_finalized = True

    db.commit()

    #  Trigger email for ALL students
    student_ids = set(sub.student_id for sub in submissions)

    for sid in student_ids:
        check_and_send_result(sid, db)

    return {"message": "All submissions approved successfully"}