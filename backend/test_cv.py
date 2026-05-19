from app.services.grading import GradingService
from app.services.parser_service import ParserService

grader = GradingService()
parser = ParserService()

# =========================================================
# FILE PATHS (UPDATE IF NEEDED)
# =========================================================
student_pdf = "./testPdfs/ans.pdf"
model_pdf = "./uploads/model_answers/modelAns.pdf"

# =========================================================
# PARSE PDFs INTO QUESTIONS
# =========================================================
model_data = parser.parse(model_pdf)
student_data = parser.parse(student_pdf)

# =========================================================
# SETTINGS (CHANGE FOR TESTING)
# =========================================================
STRICTNESS = 5  # 1 (lenient) → 5 (very strict)

TEACHER_PROMPT = "Focus on key concepts and give partial marks if logic is correct."

# =========================================================
# GRADING LOOP
# =========================================================
print("\n===== QUESTION-WISE RESULTS =====")

total_score = 0
max_total = 0

for q in model_data:

    model = model_data.get(q, "").strip()
    student = student_data.get(q, "").strip()

    if not model:
        continue

    print(f"\n--- {q} ---")

    result = grader.grade(
        student_answer=student,
        model_answer=model,
        pdf_path=student_pdf,
        max_marks=10,
        strictness=STRICTNESS,
        teacher_prompt=TEACHER_PROMPT,
        question= question
    )

    for k, v in result.items():
        print(f"{k}: {v}")

    total_score += result["final_score"]
    max_total += 10

# =========================================================
# FINAL RESULT
# =========================================================
print("\n===== FINAL RESULT =====")
print(f"Total Score: {round(total_score, 2)} / {max_total}")

if max_total > 0:
    percentage = (total_score / max_total) * 100
    print(f"Percentage: {round(percentage, 2)}%")
else:
    print("No questions found.")