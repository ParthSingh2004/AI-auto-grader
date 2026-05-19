from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


class ConceptService:

    def extract_concepts(self, text: str):
        """
        Extract important concepts dynamically using TF-IDF
        """

        vectorizer = TfidfVectorizer(stop_words="english", max_features=10)
        X = vectorizer.fit_transform([text])

        return vectorizer.get_feature_names_out()


    def concept_coverage(self, model_answer: str, student_answer: str):
        """
        Check how many important concepts are covered
        """

        model_concepts = self.extract_concepts(model_answer)

        covered = []
        missing = []

        for concept in model_concepts:
            if concept.lower() in student_answer.lower():
                covered.append(concept)
            else:
                missing.append(concept)

        coverage_score = len(covered) / max(len(model_concepts), 1)

        return coverage_score, missing


    def contradiction_penalty(self, model_answer: str, student_answer: str):
        """
        Detect contradictions using semantic similarity
        """

        # Simple logic:
        # If student answer is VERY different but still long → suspicious

        model_words = set(model_answer.lower().split())
        student_words = set(student_answer.lower().split())

        overlap = len(model_words.intersection(student_words))
        ratio = overlap / max(len(model_words), 1)

        # If very low overlap → possible contradiction
        if ratio < 0.2:
            return 2  # penalty

        return 0