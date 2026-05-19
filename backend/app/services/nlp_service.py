from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer


class NLPService:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    # =========================================================
    # 1. Semantic Similarity
    # =========================================================
    def semantic_similarity(self, student_answer: str, model_answer: str) -> float:
        embeddings = self.model.encode([student_answer, model_answer])
        score = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
        return float(score)

    # =========================================================
    # 2. Keyword Extraction (TF-IDF)
    # =========================================================
    def extract_keywords(self, text: str, top_n: int = 10):
        vectorizer = TfidfVectorizer(
                    stop_words="english",
                    ngram_range=(1,2),
                    max_features=15
                    )
        tfidf_matrix = vectorizer.fit_transform([text])

        scores = zip(
            vectorizer.get_feature_names_out(),
            tfidf_matrix.toarray()[0]
        )

        sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
        keywords = [word for word, score in sorted_scores[:top_n]]

        return keywords

    # =========================================================
    # 3. Keyword Match Score
    # =========================================================
    def keyword_score(self, model_answer: str, student_answer: str) -> float:
        keywords = self.extract_keywords(model_answer)

        if not keywords:
            return 0

        match_count = sum(
            1 for word in keywords
            if word.lower() in student_answer.lower()
        )

        return match_count / len(keywords)

    # =========================================================
    # 4. Completeness Score
    # =========================================================
    def completeness_score(self, model_answer: str, student_answer: str) -> float:
        len_model = len(model_answer.split())
        len_student = len(student_answer.split())

        if len_model == 0:
            return 0

        ratio = len_student / len_model
        return min(ratio, 1.0)

    # =========================================================
    # 5. Confidence Score
    # =========================================================
    def confidence_score(self, semantic: float, keyword: float) -> float:
        return round((semantic * 0.7 + keyword * 0.3) * 100, 2)
    
    # =====================================================================
    # 6. Clean model to ignore question words for diagram keyword matching 
    # ====================================================================
    def clean_model_answer(self, text: str):
        REMOVE_WORDS = [
            "explain", "describe", "discuss", "write",
            "diagram", "draw", "label", "showing",
            "with diagram", "illustrate","ellucidate"
            ]

        text = text.lower()

        for word in REMOVE_WORDS:
            text = text.replace(word, "")

        return text.strip()