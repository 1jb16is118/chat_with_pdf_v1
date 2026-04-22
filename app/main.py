import os
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from app.pdf_utils import extract_text_from_pdf
from app.rag_utils import create_vector_store_from_text, ask_question

load_dotenv()

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Chat with PDF API using Gemini is running"}


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        return JSONResponse(
            status_code=400,
            content={"error": "Only PDF files are allowed"}
        )

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(file_path)

    if not text.strip():
        return JSONResponse(
            status_code=400,
            content={"error": "Could not extract text from PDF"}
        )

    total_chunks = create_vector_store_from_text(text)

    return {
        "message": "PDF uploaded and processed successfully",
        "filename": file.filename,
        "chunks_created": total_chunks
    }


@app.post("/ask")
async def ask_pdf(question: str = Form(...)):
    answer = ask_question(question)
    return {
        "question": question,
        "answer": answer
    }