# Chat with PDF (RAG System)

An AI-powered application that allows users to upload PDF documents and ask questions based on the content using Retrieval-Augmented Generation (RAG).

## 🚀 Features

- Upload PDF files and extract text
- Automatic text chunking for large documents
- Semantic search using vector embeddings (FAISS)
- AI-powered question answering using Gemini LLM
- FastAPI backend with clean REST endpoints

---

## 🛠️ Tech Stack

- Python
- FastAPI
- FAISS (Vector Database)
- Google Gemini API (LLM + Embeddings)
- PyPDF (PDF text extraction)
- NumPy

---

## 📂 Project Structure

```
app/
  ├── main.py
  ├── pdf_utils.py
  ├── rag_utils.py
uploads/
.env
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd chat_with_pdf
```

### 2. Create virtual environment
```bash
python -m venv env
source env/bin/activate   # Windows: env\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup environment variables
Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## ▶️ Run the application

```bash
uvicorn app.main:app --reload
```

---

## 📡 API Endpoints

### 1. Upload PDF
**POST** `/upload-pdf`

- Upload a PDF file
- Extracts text and creates vector embeddings

---

### 2. Ask Question
**POST** `/ask`

- Input: question
- Returns answer based on PDF content

---

## 💡 How it Works

1. PDF is uploaded and text is extracted
2. Text is split into chunks
3. Each chunk is converted into embeddings
4. FAISS is used to store and search vectors
5. Relevant chunks are retrieved based on query
6. LLM generates answer using context

---

## ⚡ Future Improvements

- Multi-document support
- Persistent vector database
- UI integration (React)
- Authentication & user sessions

---

## 📌 Notes

- Only PDF files are supported
- If answer is not found, system returns fallback response

---

## 👨‍💻 Author

Vibhanshu
