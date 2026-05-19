import pytesseract
from PIL import Image
import cv2
import numpy as np
from pdf2image import convert_from_path


class CVService:

    def __init__(self):
        # ⚠️ Set this path correctly
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    # =========================================================
    # 1. Extract images from PDF
    # =========================================================
    def extract_images_from_pdf(self, pdf_path):
        images = convert_from_path(
        pdf_path,
        poppler_path=r"C:/poppler/poppler-25.12.0/Library/bin"
        )
        return images  # list of PIL images

    # =========================================================
    # 2. Detect if diagram exists
    # =========================================================
    def detect_diagram(self, images):
        return len(images) > 0

    # =========================================================
    # 3. OCR: Extract text from images
    # =========================================================
    def extract_text_from_image(self, image):
        text = pytesseract.image_to_string(image)
        return text.lower()

    # =========================================================
    # 4. Label Matching Score
    # =========================================================
    def diagram_keyword_score(self, model_answer, extracted_text):
        model_words = list(set(model_answer.lower().split()))
        model_words = [w for w in model_words if len(w) > 3]

        if not model_words:
            return 0

        match_count = sum(
            1 for word in model_words 
            if word in extracted_text or word[:-1] in extracted_text
            )

        return match_count / len(model_words)

    # =========================================================
    # 5. Basic Structure Detection (edges)
    # =========================================================
    def structure_score(self, image):
        img = np.array(image)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        edges = cv2.Canny(gray, 50, 150)

        edge_density = np.sum(edges > 0) / edges.size

        # heuristic: more edges = more structure
        return min(edge_density * 5, 1.0)

    # =========================================================
    # 6. Final Diagram Score
    # =========================================================
    def evaluate_diagram(self, pdf_path, model_answer):

        images = self.extract_images_from_pdf(pdf_path)

        if not images:
            return {
                "diagram_present": False,
                "diagram_score": 0
            }

        scores = []

        for img in images:
            extracted_text = self.extract_text_from_image(img)

            keyword = self.diagram_keyword_score(model_answer, extracted_text)
            structure = self.structure_score(img)

            score = (0.6 * keyword + 0.4 * structure)
            scores.append(score)

        final_score = max(scores) if scores else 0

        return {
            "diagram_present": True,
            "diagram_score": round(final_score, 2)
        }