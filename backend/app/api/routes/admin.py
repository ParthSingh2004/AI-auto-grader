from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.models.subject import Subject
from app.models.classroom import Classroom
from app.models.teaching_assignment import TeachingAssignment
from app.models.submission import Submission
from app.models.marks import Marks

from app.services.auth_service import AuthService
from app.services.dependencies import get_current_user
from app.services.analytics_service import AnalyticsService

router = APIRouter(tags=["Admin"])

auth = AuthService()
analytics = AnalyticsService()


# =========================================================
# HELPER: ADMIN CHECK
# =========================================================
def check_admin(user):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin allowed")


# =========================================================
# 1. CREATE CLASS
# =========================================================
@router.post("/create-class")
def create_class(
    name: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    existing = db.query(Classroom).filter(Classroom.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Class already exists")

    classroom = Classroom(name=name)
    db.add(classroom)
    db.commit()

    return {"message": "Class created successfully"}


# =========================================================
# 2. ADD STUDENT
# =========================================================
@router.post("/add-student")
def add_student(
    name: str,
    email: str,
    password: str,
    parent_email: str,
    class_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    student = User(
        name=name,
        email=email,
        password=auth.hash_password(password),
        role="student",
        parent_email=parent_email,
        class_id=class_id
    )

    db.add(student)
    db.commit()

    return {"message": "Student added successfully"}


# =========================================================
# 3. ADD TEACHER
# =========================================================
@router.post("/add-teacher")
def add_teacher(
    name: str,
    email: str,
    password: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    teacher = User(
        name=name,
        email=email,
        password=auth.hash_password(password),
        role="teacher"
    )

    db.add(teacher)
    db.commit()

    return {"message": "Teacher added successfully"}


# =========================================================
# 4. CREATE SUBJECT
# =========================================================
@router.post("/create-subject")
def create_subject(
    name: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    existing = db.query(Subject).filter(Subject.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Subject already exists")

    subject = Subject(name=name)
    db.add(subject)
    db.commit()

    return {"message": "Subject created successfully"}


# =========================================================
# 5. ASSIGN TEACHER TO CLASS + SUBJECT
# =========================================================
@router.post("/assign-teacher")
def assign_teacher(
    teacher_id: int,
    subject_id: int,
    class_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    assignment = TeachingAssignment(
        teacher_id=teacher_id,
        subject_id=subject_id,
        class_id=class_id
    )

    db.add(assignment)
    db.commit()

    return {"message": "Teacher assigned successfully"}


# =========================================================
# 6. CLASS PERFORMANCE
# =========================================================
@router.get("/class-performance")
def class_performance(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    check_admin(current_user)

    students = db.query(User).filter(User.role == "student").all()

    student_results = []

    for student in students:

        submissions = db.query(Submission).filter(
            Submission.student_id == student.id,
            Submission.status == "approved"
        ).all()

        total_marks = 0
        total_max = 0

        for sub in submissions:
            marks = db.query(Marks).filter(
                Marks.submission_id == sub.id
            ).all()

            total_marks += sum(
                m.teacher_marks if m.teacher_marks is not None else m.ai_marks
                for m in marks
            )

            total_max += len(marks) * 10

        percentage = (total_marks / total_max) * 100 if total_max else 0

        student_results.append({
            "student_id": student.id,
            "name": student.name,
            "percentage": round(percentage, 2)
        })

    class_avg = analytics.calculate_class_average(
        [s["percentage"] for s in student_results]
    )

    ranked_students = analytics.rank_students(student_results)

    return {
        "class_average": class_avg,
        "students": ranked_students
    }