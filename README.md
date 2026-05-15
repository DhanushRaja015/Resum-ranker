# Resume Ranker AI

An easy-to-run demo that ranks resume PDFs against a job description using TF-IDF and cosine similarity.

Live demo: run locally (backend on port 8000, frontend on port 5173)

## ⚡ Quick Setup (Windows - Easiest Way)

**For first-time setup:**
1. Double-click `setup_backend.bat` (installs Python dependencies)
2. Double-click `setup_frontend.bat` (installs Node dependencies)

**To run the app:**
1. Double-click `run_backend.bat` (starts backend server)
2. Double-click `run_frontend.bat` (starts frontend server)
3. Open http://localhost:5173 in your browser

**Having issues?** See [SETUP.md](SETUP.md) for detailed troubleshooting

---

## 🚀 Manual Setup (All Platforms)

**Step 1: Clone the repository**
```bash
git clone https://github.com/Sanjai-Kumar-B/Resume-Ranker.git
cd Resume-Ranker
```

**Step 2: Start Backend (Open Terminal 1)**
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --reload --port 8000
```
Backend runs at: http://localhost:8000

**Step 3: Start Frontend (Open Terminal 2)**
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at: http://localhost:5173

**Step 4: Test**
- Open http://localhost:5173
- Paste `sample_data/job_description.txt` content
- Upload PDFs from `sample_data/`
- Click "Rank Resumes"

## Highlights

- FastAPI backend (PDF extraction with pdfminer.six)
- TF-IDF + cosine similarity (scikit-learn)
- React + Vite frontend with Tailwind CSS for a polished UI
- Drag & drop resume uploads, animated match bars, and ranked candidate cards

## Quick Start (Windows PowerShell)

Prerequisites:
- Python 3.11+
- Node.js 18+

### 1) Clone the Repository

```powershell
git clone https://github.com/Sanjai-Kumar-B/Resume-Ranker.git
cd Resume-Ranker
```

### 2) Start the Backend (Terminal 1)

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install Python dependencies
pip install -r backend/requirements.txt

# Run the FastAPI server
python -m uvicorn backend.main:app --reload --port 8000
```

✅ Backend running at: **http://localhost:8000**

### 3) Start the Frontend (Terminal 2 - New Window)

```powershell
# Navigate to frontend folder
cd frontend

# Install Node dependencies
npm install

# Start Vite dev server
npm run dev
```

✅ Frontend running at: **http://localhost:5173** (or 5174 if 5173 is busy)

### 4) Test the Application

1. **Open** http://localhost:5173 (or 5174) in your browser
2. **Paste** the content from `sample_data/job_description.txt` into the Job Description textarea
3. **Upload** the 5 PDF files from `sample_data/` folder (drag & drop or click to browse)
4. **Click** "Rank Resumes" button
5. **View** the ranked results with match scores!

Expected top result: Sarah Chen (~90-95% match)

## Project Structure

```
Resume-Ranker/
├── backend/                # FastAPI app and Python deps
├── frontend/               # React + Vite + Tailwind
├── sample_data/            # job_description and sample resume PDFs
├── .gitignore
└── README.md
```

## How it works (brief)

1. PDF text extracted via `pdfminer.six`
2. Text cleaned and vectorized with TF-IDF
3. Cosine similarity between JD and each resume
4. Results returned (filename + score) sorted highest->lowest

## Notes & Next Steps

- This is a demo: for production you should add authentication, file validation, OCR for scanned PDFs, and rate limiting.
- If you want, I can add a GitHub Action to run a simple test or format/linters before push.

---

If you'd like a shorter README variant or to include screenshots, tell me where to place them and I'll add them.
