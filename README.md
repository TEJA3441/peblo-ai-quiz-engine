# Peblo AI Quiz Engine

## 📌 Overview

This project is a backend system that ingests educational PDF content and converts it into interactive quiz questions using an LLM. It also implements adaptive difficulty based on student performance.

The system simulates a mini version of Peblo’s AI-powered learning platform.

---

## ⚙️ Tech Stack

* **Backend:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **LLM:** Groq (Llama 3.1)
* **PDF Processing:** PyMuPDF (fitz)
* **Environment Management:** python-dotenv

---

## 🏗️ System Architecture

```
PDF Upload
   ↓
Text Extraction (PyMuPDF)
   ↓
Chunking (400 words)
   ↓
Store in Database (Chunks)
   ↓
LLM (Groq API)
   ↓
Generate Quiz Questions
   ↓
Store Questions in DB
   ↓
Serve via API
   ↓
Student Answers
   ↓
Adaptive Difficulty Logic
```

---

## 📂 Project Structure

```
peblo-ai-quiz-engine/

app/
│
├── main.py
│
├── database/
│   └── db.py
│
├── models/
│   └── models.py
│
├── schemas/
│   └── schemas.py
│
├── services/
│   ├── pdf_service.py
│   ├── chunk_service.py
│   ├── llm_service.py
│   ├── adaptive_service.py
│
├── api/
│   ├── ingest.py
│   ├── quiz.py
│   ├── answer.py
│
.env.example
requirements.txt
README.md
```

---

## 🚀 Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/your-username/peblo-ai-quiz-engine.git
cd peblo-ai-quiz-engine
```

---

### 2. Create virtual environment

```
python -m venv venv
```

#### Activate:

**Windows:**

```
venv\Scripts\activate
```

**Mac/Linux:**

```
source venv/bin/activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Configure environment variables

Create `.env` file:

```
cp .env.example .env
```

Add values:

```
GROQ_API_KEY=your_api_key
DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/quiz_db
```

⚠️ Do NOT commit `.env` file.

---

### 5. Run the backend server

```
uvicorn app.main:app --reload
```

---

### 6. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 🧪 API Testing Guide

### 1. Ingest PDF

**POST /ingest**

Upload a PDF file.

---

### 2. Generate Quiz

**POST /generate-quiz**

Generates quiz questions from stored chunks.

---

### 3. Get Quiz Questions

**GET /quiz?difficulty=easy&limit=5**

Returns 5 questions of selected difficulty.

---

### 4. Submit Answer

**POST /submit-answer**

Example request:

```
{
  "student_id": "S001",
  "question_id": 1,
  "selected_answer": "3"
}
```

---

## 🔁 Adaptive Difficulty Logic

The system adjusts difficulty based on student performance:

* If most answers are correct → difficulty increases
* If most answers are incorrect → difficulty decreases

Example:

```
Easy → Medium → Hard
Hard → Medium → Easy
```

---

## 📊 Sample Output

### Example Question

```
{
  "question": "How many sides does a triangle have?",
  "type": "MCQ",
  "options": ["2", "3", "4", "5"],
  "answer": "3",
  "difficulty": "easy",
  "chunk_id": 1
}
```

---

### Example API Response

```
{
  "difficulty": "easy",
  "count": 5,
  "questions": [...]
}
```

---

## 🧠 Features Implemented

* PDF content ingestion
* Text extraction and cleaning
* Content chunking
* LLM-based quiz generation
* Multiple question types (MCQ, True/False, Fill in the blank)
* PostgreSQL-based structured storage
* Quiz retrieval API
* Student answer submission
* Adaptive difficulty system

---

## ⚠️ Notes

* API keys are managed using environment variables
* No secrets are committed in the repository
* Designed for local development and testing

---

## 🎯 Future Improvements (Optional)

* Topic-based filtering
* Duplicate question detection
* Embedding-based similarity search
* Question quality validation
* Caching for faster responses

---

## 📌 Final Note

This project is built as part of the Peblo AI Backend Engineer Challenge and demonstrates the design of an AI-powered content ingestion and adaptive quiz generation system.
