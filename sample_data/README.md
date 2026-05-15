# Sample Data for Resume Ranker

This folder contains sample resumes and a job description for testing the Resume Ranker application.

## Contents

### Job Description
- `job_description.txt` - A sample job posting for a Senior Full Stack Developer with AI/ML focus

### Sample Resumes (Text Format)
1. **Sarah Chen** - `resume_sarah_chen.txt`
   - **Match Level**: HIGH (90%+ expected)
   - Senior Full Stack Developer with 6 years experience
   - Strong in React, Python, FastAPI, AI/ML (scikit-learn, TensorFlow, PyTorch)
   - NLP experience, AWS, Docker, microservices
   - Perfect match for the job description

2. **Michael Rodriguez** - `resume_michael_rodriguez.txt`
   - **Match Level**: MEDIUM (60-70% expected)
   - Software Engineer with 4 years experience
   - React, Node.js, Django, Python experience
   - Missing AI/ML skills and advanced cloud experience
   - Good full-stack foundation but lacks ML expertise

3. **Jennifer Wong** - `resume_jennifer_wong.txt`
   - **Match Level**: MEDIUM-HIGH (70-80% expected)
   - Data Scientist with 7 years experience
   - Expert in ML/AI (scikit-learn, TensorFlow, PyTorch, NLP)
   - Strong Python, but limited React/frontend experience
   - Great ML skills but weaker on full-stack development

4. **Alex Thompson** - `resume_alex_thompson.txt`
   - **Match Level**: LOW-MEDIUM (40-50% expected)
   - Frontend Developer with 5 years experience
   - Expert React, TypeScript, Tailwind CSS
   - No backend Python experience (Node.js only basic)
   - No AI/ML, cloud, or database experience
   - Strong frontend but missing most backend/ML requirements

5. **David Kim** - `resume_david_kim.txt`
   - **Match Level**: MEDIUM (65-75% expected)
   - Backend Engineer with 8 years experience
   - Python expert (FastAPI, Django, Flask)
   - Strong AWS, Docker, Kubernetes, PostgreSQL
   - No React/Vue/Angular experience
   - No AI/ML background
   - Great backend but missing frontend and ML skills

## Expected Ranking (Highest to Lowest Match)

Based on the job description, the expected ranking should be:
1. **Sarah Chen** (~90-95%) - Has everything: React, Python, FastAPI, ML, AWS
2. **Jennifer Wong** (~75-80%) - Strong ML/AI and Python, some web dev
3. **David Kim** (~70-75%) - Excellent backend (Python, FastAPI, AWS) but no frontend/ML
4. **Michael Rodriguez** (~60-65%) - Full-stack but junior level, no ML
5. **Alex Thompson** (~45-50%) - Strong frontend only, missing backend and ML

## How to Generate PDFs

Run the Python script to convert text files to PDF format:

```powershell
cd d:\kishore_kd\sample_data
pip install reportlab
python create_pdfs.py
```

This will create 5 PDF files:
- `resume_sarah_chen.pdf`
- `resume_michael_rodriguez.pdf`
- `resume_jennifer_wong.pdf`
- `resume_alex_thompson.pdf`
- `resume_david_kim.pdf`

## How to Test

1. Make sure both backend (port 8000) and frontend (port 5173) are running
2. Open http://localhost:5173 in your browser
3. Copy the content from `job_description.txt` and paste it into the "Job Description" text area
4. Upload the 5 PDF resume files (drag & drop or click to select)
5. Click "Rank Resumes"
6. Review the results - Sarah Chen should rank highest!

## Testing Different Scenarios

You can modify the job description to test different scenarios:
- **Frontend-focused job**: Alex Thompson should rank higher
- **ML/AI-focused job**: Jennifer Wong should rank highest
- **Backend/DevOps job**: David Kim should rank highest
- **Balanced full-stack**: Sarah Chen remains the best match

Enjoy testing the Resume Ranker! 🚀
