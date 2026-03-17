from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.models import Chunk, Question
from app.services.llm_service import generate_questions

router = APIRouter()


@router.post("/generate-quiz")
def generate_quiz(db: Session = Depends(get_db)):

    chunks = db.query(Chunk).all()

    for chunk in chunks:

        questions = generate_questions(chunk.text)

        for q in questions:

            question = Question(

                chunk_id=chunk.id,

                question=q.get("question"),

                type=q.get("type"),

                options=q.get("options"),

                answer=q.get("answer"),

                difficulty=q.get("difficulty", "easy")
            )

            db.add(question)

    db.commit()

    return {"message": "Questions generated"}
    

@router.get("/quiz")
def get_quiz(
    difficulty: str = "easy",
    limit: int = 5,
    db: Session = Depends(get_db)
):

    questions = db.query(Question).filter(
        Question.difficulty == difficulty
    ).limit(limit).all()

    return {
        "difficulty": difficulty,
        "count": len(questions),
        "questions": questions
    }