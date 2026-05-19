from sqlalchemy.orm import Session
from app.models.submission import Submission
from app.models.subject_status import SubjectStatus
from app.models.teaching_assignment import TeachingAssignment
from app.models.user import User
from app.models.marks import Marks
from app.models.subject import Subject
from app.services.email_service import EmailService


def check_and_send_result(student_id: int, db: Session):

    email_service = EmailService()

    # 📥 Get student
    student = db.query(User).filter(User.id == student_id).first()

    if not student:
        return

    class_id = student.class_id

    # 📚 Get all subjects of this class
    assignments = db.query(TeachingAssignment).filter(
        TeachingAssignment.class_id == class_id
    ).all()

    subjects = [a.subject_id for a in assignments]

    # 🔍 Check if ALL subjects finalized
    for subject_id in subjects:
        key = f"{subject_id}_{class_id}"

        status = db.query(SubjectStatus).filter(
            SubjectStatus.subject == key
        ).first()

        if not status or not status.is_finalized:
            return  # ❌ Not ready yet

    # ✅ ALL subjects finalized → generate result

    report = []
    total_marks = 0
    subject_count = 0

    for subject_id in subjects:

        subject = db.query(Subject).filter(
            Subject.id == subject_id
        ).first()

        submission = db.query(Submission).filter(
            Submission.student_id == student_id,
            Submission.subject_id == subject_id
        ).first()

        marks = db.query(Marks).filter(
            Marks.submission_id == submission.id
        ).all()

        total = sum(
            m.teacher_marks if m.teacher_marks else m.ai_marks
            for m in marks
        )

        # 📊 class average
        all_subs = db.query(Submission).filter(
            Submission.class_id == class_id,
            Submission.subject_id == subject_id
        ).all()

        class_totals = []

        for s in all_subs:
            mks = db.query(Marks).filter(
                Marks.submission_id == s.id
            ).all()

            class_totals.append(sum(
                m.teacher_marks if m.teacher_marks else m.ai_marks
                for m in mks
            ))

        class_avg = sum(class_totals) / len(class_totals)

        report.append({
            "subject": subject.name,
            "marks": total,
            "avg": round(class_avg, 2)
        })

        total_marks += total
        subject_count += 1

    student_avg = total_marks / subject_count
    class_avg_overall = sum(r["avg"] for r in report) / subject_count

    # 🧠 Performance
    if student_avg > class_avg_overall:
        performance = "Above Average"
    elif student_avg < class_avg_overall:
        performance = "Below Average"
    else:
        performance = "Average"

    # 📧 Email body
    body = f"Dear {student.name},\n\nYour Results:\n\n"

    for r in report:
        body += f"{r['subject']}: {r['marks']} (Class Avg: {r['avg']})\n"

    body += f"\nOverall Performance: {performance}"

    # 📧 Send to student
    email_service.send_email(
        to_email=student.email,
        subject="Your Exam Results",
        body=body
        )

    # 📧 Send to parent (if exists)
    if student.parent_email and student.parent_email.strip():
        email_service.send_email(
        to_email=student.parent_email,
        subject="Your Child's Exam Results",
        body= f"Dear Parent,\n\nHere are the results for {student.name}:\n\n"
        )