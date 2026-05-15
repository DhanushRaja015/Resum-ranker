# Resume Ranker - Quick Testing Guide

## ✅ Sample Data Ready!

I've created **5 sample resumes** and a **job description** in the `sample_data` folder for testing.

## 📁 Sample Files Location
```
d:\kishore_kd\sample_data\
```

## 🎯 Expected Results

When you test with the provided job description (Senior Full Stack Developer - AI/ML Focus), you should see this ranking:

1. **Sarah Chen** (~90-95% match) ⭐⭐⭐
   - Has everything: React, Python, FastAPI, ML (scikit-learn, TensorFlow), AWS
   
2. **Jennifer Wong** (~75-80% match) ⭐⭐
   - Strong ML/AI expert but limited frontend/full-stack experience
   
3. **David Kim** (~70-75% match) ⭐⭐
   - Excellent backend (Python, FastAPI, AWS) but no frontend or ML
   
4. **Michael Rodriguez** (~60-65% match) ⭐
   - Good full-stack foundation but junior level, no ML experience
   
5. **Alex Thompson** (~45-50% match) ⭐
   - Strong frontend only, missing backend Python and ML entirely

## 🚀 How to Test Right Now

### Step 1: Open the Application
Navigate to: **http://localhost:5173**

### Step 2: Copy the Job Description
Open this file and copy all content:
```
d:\kishore_kd\sample_data\job_description.txt
```

### Step 3: Paste Job Description
Paste it into the "Job Description" text area on the left side of the app.

### Step 4: Upload Resume PDFs
Click the file input or drag & drop these 5 PDF files:
- `resume_sarah_chen.pdf`
- `resume_michael_rodriguez.pdf`
- `resume_jennifer_wong.pdf`
- `resume_alex_thompson.pdf`
- `resume_david_kim.pdf`

All located in: `d:\kishore_kd\sample_data\`

### Step 5: Click "Rank Resumes"
Wait a few seconds for processing.

### Step 6: View Results
You should see:
- Sarah Chen ranked #1 with the highest match percentage (green bar)
- Results sorted from highest to lowest match
- Color-coded progress bars (green = >70%, yellow = 50-70%, red = <50%)

## 🧪 Try Different Scenarios

### Test Frontend-Focused Role
Modify the job description to focus on React/TypeScript/Frontend skills.
**Expected**: Alex Thompson ranks higher.

### Test Pure ML/AI Role
Modify to focus on machine learning, NLP, TensorFlow, PyTorch.
**Expected**: Jennifer Wong ranks highest.

### Test Backend/DevOps Role
Modify to focus on FastAPI, Docker, Kubernetes, AWS infrastructure.
**Expected**: David Kim ranks highest.

## 📊 Understanding the Results

The ranking algorithm uses:
- **TF-IDF Vectorization**: Converts text to numerical vectors based on word importance
- **Cosine Similarity**: Measures similarity between job description and each resume
- **Score**: Percentage match (0-100%)

Higher scores mean more shared important keywords and concepts between the job description and resume.

## ✨ Tips for Best Results

1. **Longer, detailed job descriptions** work better (more keywords to match)
2. **Technical terms** are weighted higher by TF-IDF (e.g., "FastAPI", "React", "scikit-learn")
3. **Common words** are automatically down-weighted
4. **Exact skill matches** boost scores significantly

Enjoy testing the Resume Ranker! 🎉
