from fastapi import APIRouter, UploadFile, File, Depends
import shutil

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.models import Source, Chunk
from app.services.pdf_service import extract_text
from app.services.chunk_service import chunk_text

router = APIRouter()


@router.post("/ingest")
def ingest_pdf(file: UploadFile = File(...), db: Session = Depends(get_db)):

    path = f"data/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    source = Source(
        title=file.filename,
        subject="unknown",
        grade=1
    )

    db.add(source)
    db.commit()
    db.refresh(source)

    text = extract_text(path)

    chunks = chunk_text(text)

    for chunk in chunks:

        db.add(
            Chunk(
                source_id=source.id,
                text=chunk
            )
        )

    db.commit()

    return {"chunks_created": len(chunks)}