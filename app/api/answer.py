from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.models import Question, StudentAnswer
from app.schemas.schemas import SubmitAnswer
from app.services.adaptive_service import adjust_difficulty

router = APIRouter()


@router.post("/submit-answer")
def submit_quiz_answer(payload: SubmitAnswer, db: Session = Depends(get_db)):

    question = db.query(Question).filter(
        Question.id == payload.question_id
    ).first()

    correct = payload.selected_answer == question.answer

    # save answer
    answer = StudentAnswer(
        student_id=payload.student_id,
        question_id=payload.question_id,
        selected_answer=payload.selected_answer,
        is_correct=str(correct)
    )

    db.add(answer)
    db.commit()

    # get last 5 answers of this student
    answers = db.query(StudentAnswer).filter(
        StudentAnswer.student_id == payload.student_id
    ).order_by(StudentAnswer.id.desc()).limit(5).all()

    # calculate score
    correct_count = sum(1 for a in answers if a.is_correct == "True")

    # determine next difficulty
    current_difficulty = question.difficulty

    if correct_count >= 4:
        new_difficulty = "hard" if current_difficulty == "medium" else "medium"
    elif correct_count <= 2:
        new_difficulty = "easy" if current_difficulty == "medium" else "medium"
    else:
        new_difficulty = current_difficulty

    return {
        "correct": correct,
        "score_last_5": correct_count,
        "next_difficulty": new_difficulty
    }