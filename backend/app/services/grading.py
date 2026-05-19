from app.services.nlp_service import NLPService
from app.services.cv_service import CVService
from app.services.llm_service import LLMService
from app.services.concept_service import ConceptService

nlp = NLPService()
cv = CVService()
llm = LLMService()
concept = ConceptService()


# =========================================================
# CHECK IF DIAGRAM REQUIRED
# =========================================================
def requires_diagram(model_answer):
    keywords = ["diagram", "draw", "label", "graph"]
    return any(word in model_answer.lower() for word in keywords)


class GradingService:

    def grade(
        self,
        student_answer,
        model_answer,
        pdf_path=None,
        max_marks=10,
        strictness=3,
        teacher_prompt="",
        question=""
    ):

        # =========================================================
        # SAFETY CHECKS
        # =========================================================
        if not student_answer or not student_answer.strip():
            return {
                "semantic_score": 0,
                "keyword_score": 0,
                "completeness_score": 0,
                "confidence": 0,
                "final_score": 0,
                "missing_keywords": [],
                "diagram_present": False,
                "diagram_score": 0,
                "feedback": "No answer provided."
            }

        if not model_answer or not model_answer.strip():
            raise ValueError("Model answer is empty.")

        # =========================================================
        # CLEAN MODEL ANSWER
        # =========================================================
        clean_model = nlp.clean_model_answer(model_answer)

        # =========================================================
        # NLP SCORING
        # =========================================================
        semantic = nlp.semantic_similarity(student_answer, clean_model)
        keyword = nlp.keyword_score(clean_model, student_answer)
        completeness = nlp.completeness_score(clean_model, student_answer)

        base_score = (
            0.7 * semantic +
            0.2 * keyword +
            0.1 * completeness
        )

        nlp_score = base_score * max_marks

        # =========================================================
        # LLM GRADING
        # =========================================================
        llm_result = llm.grade_answer(
            question=question,
            model_answer=model_answer,
            student_answer=student_answer,
            max_marks=max_marks,
            strictness=strictness,
            teacher_prompt=teacher_prompt
        )

        llm_score = llm_result.get("marks", 0)
        # feedback = llm_result.get("feedback", "")
        missing = llm_result.get("missing_points", [])

        # =========================================================
        # CONFIDENCE DECISION (HYBRID LOGIC)
        # =========================================================
        confidence = nlp.confidence_score(semantic, keyword)

        if confidence < 60:
            final_score = llm_score
        else:
            final_score = nlp_score

        # =========================================================
        # DYNAMIC CONCEPT ANALYSIS (🔥 CORE INTELLIGENCE)
        # =========================================================
        coverage_score, missing_concepts = concept.concept_coverage(
            model_answer, student_answer
        )

        contradiction_penalty = concept.contradiction_penalty(
            model_answer, student_answer
        )

        # Controlled scaling (not too harsh)
        final_score = final_score * (0.6 + 0.4 * coverage_score)

        # Penalize contradictions
        final_score -= contradiction_penalty

        # Prevent negative score
        final_score = max(final_score, 0)

        # =========================================================
        # DIAGRAM EVALUATION
        # =========================================================
        diagram_score = 0
        diagram_present = False

        if pdf_path:
            diagram_result = cv.evaluate_diagram(pdf_path, model_answer)
            diagram_score = diagram_result["diagram_score"]
            diagram_present = diagram_result["diagram_present"]

        # Apply diagram logic
        if requires_diagram(model_answer):
            if not diagram_present:
                final_score *= 0.7
            else:
                final_score += 1

        # =========================================================
        # FINAL NORMALIZATION
        # =========================================================
        final_score = min(final_score, max_marks)

        # =========================================================
        # RETURN RESULT
        # =========================================================
        return {
            "semantic_score": round(semantic, 3),
            "keyword_score": round(keyword, 3),
            "completeness_score": round(completeness, 3),
            "confidence": confidence,
            "final_score": round(final_score, 2),
            "missing_keywords": missing_concepts if missing_concepts else missing,
            "diagram_present": diagram_present,
            "diagram_score": diagram_score,
            # "feedback": feedback
        }