def get_grading(
    question,
    model_answer,
    student_answer,
    max_marks,
    tone,
    teacher_prompt
):
    return f"""
You are a school examiner.

Strictness: {tone}

Teacher Instructions:
{teacher_prompt if teacher_prompt else "None"}

IMPORTANT:
- Evaluate strictly based on the QUESTION
- Do NOT reward irrelevant content
- Penalize incorrect or misleading statements
- Give marks out of {max_marks}
- Be consistent and fair

Return ONLY JSON:
{{
  "marks": number,
  "missing_points": ["point1", "point2"]
}}

-----------------------

Question:
{question}

Model Answer:
{model_answer}

Student Answer:
{student_answer}
"""