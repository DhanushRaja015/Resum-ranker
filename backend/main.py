from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import io
import re
from pdfminer.high_level import extract_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = FastAPI()

# Allow the frontend (Vite default port) to talk to the API
origins = [
    "http://localhost:5173",
    "http://localhost:5174",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def extract_text_from_pdf_bytes(b: bytes) -> str:
    """Extract text from PDF bytes using pdfminer.six."""
    try:
        with io.BytesIO(b) as fh:
            text = extract_text(fh)
            return text or ""
    except Exception:
        return ""


def clean_text(s: str) -> str:
    # Basic cleaning: remove excessive whitespace and non-printable/special characters
    if not s:
        return ""
    s = s.replace("\n", " ").replace("\r", " ")
    # Keep letters, numbers, punctuation commonly useful for resumes
    s = re.sub(r"[^A-Za-z0-9\s\.,;:()\-_/]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


@app.post("/rank")
async def rank(files: List[UploadFile] = File(...), job_description: str = Form(...)):
    """
    Accepts multiple PDF files and a job description string (form-data).
    Returns a JSON object with a sorted list of candidate filenames and match scores (percentage).
    """
    filenames = []
    resumes = []

    for f in files:
        content = await f.read()
        text = extract_text_from_pdf_bytes(content)
        text = clean_text(text)
        filenames.append(f.filename)
        resumes.append(text)

    # If no resumes or empty job description, return an empty list
    jd_clean = clean_text(job_description)
    if not jd_clean or not resumes:
        return {"results": []}

    documents = [jd_clean] + resumes

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    vectors = tfidf_matrix.toarray()

    jd_vec = vectors[0].reshape(1, -1)
    resume_vecs = vectors[1:]

    # Compute cosine similarity: returns array of shape (1, n_resumes)
    sims = cosine_similarity(jd_vec, resume_vecs)[0]

    results = []
    for name, score in zip(filenames, sims):
        results.append({"filename": name, "score": round(float(score) * 100, 1)})

    results_sorted = sorted(results, key=lambda x: x["score"], reverse=True)

    return {"results": results_sorted}
