# AI Auto Grader

An intelligent grading system that automates evaluation of answer scripts and assignments using Advanced Natural Language Processing (NLP), Computer Vision (CV), and Large Language Models (LLMs).

## Project Structure

The project consists of two main parts:

- **`/backend`**: FastAPI application handling Database operations, user authentication, PDF/document parsing, and grading pipelines.
- **`/frontend`**: React + Vite application providing the user interface for administrators, teachers, and students.

## Features

- **Automated Grading**: Leverages NLP and LLMs to grade answers.
- **Document Processing**: Uses computer vision and parser services to extract text from uploads.
- **Role-based Dashboards**: Custom interfaces for Admins, Teachers, and Students.
- **Analytics & Insights**: Analytics dashboard displaying class and subject metrics.

## Getting Started

### Backend Setup
1. Navigate to `/backend`.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the development server:
   ```bash
   python run.py
   ```

### Frontend Setup
1. Navigate to `/frontend`.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
