class FeedbackService:

    def generate(self, grading_result):
        feedback = []

        if grading_result["similarity"] > 0.8:
            feedback.append("Excellent answer.")
        elif grading_result["similarity"] > 0.5:
            feedback.append("Good answer but missing some depth.")
        else:
            feedback.append("Answer is incomplete or incorrect.")

        if grading_result["keyword_score"] < 0.5:
            feedback.append("Important concepts are missing.")

        if grading_result["matched_keywords"]:
            feedback.append(f"Covered keywords: {', '.join(grading_result['matched_keywords'])}")

        return " ".join(feedback)