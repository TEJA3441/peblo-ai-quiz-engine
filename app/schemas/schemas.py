from pydantic import BaseModel


class SubmitAnswer(BaseModel):

    student_id: str

    question_id: int

    selected_answer: str