from tkinter import Image

import fitz  # PyMuPDF
import docx
import re

import pytesseract


class ParserService:

    # ---------------------------
    # PDF TEXT EXTRACTION
    # ---------------------------
    def extract_text_from_pdf(self, file_path: str) -> str:
        text = ""
        doc = fitz.open(file_path)

        for page in doc:
            text_page = page.get_text()

            # If empty → fallback to OCR
            if not text_page.strip():
                import pytesseract
                import numpy as np
                from PIL import Image

                pix = page.get_pixmap()
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

                text_page = pytesseract.image_to_string(img, config="--psm 6")

            text += text_page + "\n"

        return text

    # ---------------------------
    # DOCX TEXT EXTRACTION
    # ---------------------------
    def extract_text_from_docx(self, file_path: str) -> str:
        doc = docx.Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])

    # ---------------------------
    # QUESTION SPLITTING
    # ---------------------------
    def split_into_questions(self, text: str) -> dict:
        """
        Returns:
        {
            "Q1": {
                "question": "...",
                "answer": "..."
            }
        }
        """

        import re

        pattern = r"(Q\d+|Question\s*\d+|\d+\.)"
        parts = re.split(pattern, text)

        questions = {}
        current_q = None

        for part in parts:
            part = part.strip()

            if not part:
                continue

            if re.match(pattern, part):
                q_num = re.findall(r"\d+", part)[0]
                current_q = f"Q{q_num}"
                questions[current_q] = {"question": "", "answer": ""}
            else:
                if current_q:
                    # Split first line as question, rest as answer
                    lines = part.split("\n", 1)

                    if len(lines) == 2:
                        questions[current_q]["question"] = lines[0].strip()
                        questions[current_q]["answer"] = lines[1].strip()
                    else:
                        questions[current_q]["answer"] = part.strip()

        return questions

    # ---------------------------
    # MAIN PARSER
    # ---------------------------
    def parse(self, file_path: str) -> dict:
        if file_path.endswith(".pdf"):
            text = self.extract_text_from_pdf(file_path)
        elif file_path.endswith(".docx"):
            text = self.extract_text_from_docx(file_path)
        else:
            raise ValueError("Unsupported file format")

        return self.split_into_questions(text)