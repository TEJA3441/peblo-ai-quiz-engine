from sqlalchemy import Column, Integer, String, JSON, ForeignKey
from app.database.db import Base


class Source(Base):
    __tablename__ = "sources"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    subject = Column(String)
    grade = Column(Integer)


class Chunk(Base):
    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True)
    source_id = Column(Integer, ForeignKey("sources.id"))
    text = Column(String)


class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True)

    chunk_id = Column(Integer, ForeignKey("chunks.id"))

    question = Column(String)

    type = Column(String)

    options = Column(JSON)

    answer = Column(String)

    difficulty = Column(String)


class StudentAnswer(Base):
    __tablename__ = "student_answers"

    id = Column(Integer, primary_key=True)

    student_id = Column(String)

    question_id = Column(Integer)

    selected_answer = Column(String)

    is_correct = Column(String)