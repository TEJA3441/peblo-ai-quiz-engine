from fastapi import FastAPI

from app.database.db import Base, engine
from app.api import ingest, quiz, answer

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Peblo AI Quiz Engine")

app.include_router(ingest.router)
app.include_router(quiz.router)
app.include_router(answer.router)