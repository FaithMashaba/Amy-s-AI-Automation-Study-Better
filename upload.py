import os
import PyPDF2

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Document
from ai import generate_summary, extract_keywords, generate_quiz

router = APIRouter()

UPLOAD_FOLDER = "uploads"

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def extract_pdf_text(pdf_path):
    """
    Reads all text from a PDF file.
    """
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    # Only allow PDF files
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    # Save uploaded file
    with open(filepath, "wb") as buffer:
        buffer.write(await file.read())

    # Extract text
    extracted_text = extract_pdf_text(filepath)

    if extracted_text.strip() == "":
        extracted_text = "No readable text found."

    # AI Processing
    summary = generate_summary(extracted_text)
    keywords = extract_keywords(extracted_text)
    quiz = generate_quiz(extracted_text)

    # Save to database
    new_document = Document(
        filename=file.filename,
        filepath=filepath,
        summary=summary,
        keywords=keywords,
        quiz=quiz,
        owner_id=1   # Replace later with logged-in user's ID
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return {
        "message": "Document uploaded successfully.",
        "document_id": new_document.id,
        "filename": new_document.filename,
        "summary": summary,
        "keywords": keywords,
        "quiz": quiz
    }


@router.get("/documents")
def get_documents(db: Session = Depends(get_db)):

    documents = db.query(Document).all()

    return documents


@router.get("/document/{document_id}")
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return document


@router.delete("/document/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Delete PDF file
    if os.path.exists(document.filepath):
        os.remove(document.filepath)

    db.delete(document)
    db.commit()

    return {
        "message": "Document deleted successfully."
    }