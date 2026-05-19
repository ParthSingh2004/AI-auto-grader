import requests
import json
from app.pts.evaluation_config import get_grading


class LLMService:

    def grade_answer(
        self,
        question,
        model_answer,
        student_answer,
        max_marks=10,
        strictness=3,  # ✅ DEFAULT = BALANCED
        teacher_prompt=""
    ):
        """
        Local LLM grading using TinyLlama via Ollama
        """

        # =========================================================
        # STRICTNESS MAP
        # =========================================================
        strictness_map = {
            1: "very lenient, give marks generously",
            2: "lenient, allow minor mistakes",
            3: "balanced and fair",
            4: "strict, penalize mistakes clearly",
            5: "very strict, deduct marks for even small errors"
        }

        tone = strictness_map.get(strictness, "balanced and fair")

        # =========================================================
        # LLM GRADER PROMPTER
        # =========================================================
        prompter = get_grading(
                question=question,
                model_answer=model_answer,
                student_answer=student_answer,
                max_marks=max_marks,
                tone=tone,
                teacher_prompt=teacher_prompt
                )

        # =========================================================
        # CALL LOCAL LLM (OLLAMA)
        # =========================================================
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "tinyllama",  
                    "prompt": prompter,
                    "stream": False
                },
                timeout=60
            )

            result_text = response.json().get("response", "")

            # =====================================================
            # PARSE JSON SAFELY
            # =====================================================
            try:
                result = json.loads(result_text)
            except:
                # fallback if model gives bad JSON
                result = {
                    "marks": max_marks * 0.5,
                    # "feedback": result_text.strip(),
                    "missing_points": []
                }

            return result

        # =========================================================
        # FULL FAIL SAFE (VERY IMPORTANT)
        # =========================================================
        except Exception as e:
            return {
                "marks": max_marks * 0.5,
                # "feedback": f"Local LLM failed: {str(e)}",
                "missing_points": []
            }