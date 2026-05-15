# Resume Ranker AI - Complete Setup Guide

This guide will help you set up and run the Resume Ranker AI application from scratch.

## ⚠️ Common Issues & Solutions

### Issue 1: "Python not found" or "python: command not found"
**Solution:** Install Python 3.11+ from https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

### Issue 2: "Node/npm not found"
**Solution:** Install Node.js 18+ from https://nodejs.org/
- Download the LTS version
- npm comes with Node.js automatically

### Issue 3: "Module not found" errors
**Solution:** You MUST install dependencies first (see steps below)

### Issue 4: Backend starts but frontend can't connect
**Solution:** Make sure backend is running on port 8000 before starting frontend

### Issue 5: Port already in use
**Solution:** 
- Kill the process using that port, OR
- Vite will automatically try port 5174 if 5173 is busy

## 📋 Prerequisites - Install These First

Before running the application, install:

1. **Python 3.11 or higher**
   - Download: https://www.python.org/downloads/
   - Verify: `python --version` (should show 3.11+)

2. **Node.js 18 or higher**
   - Download: https://nodejs.org/
   - Verify: `node --version` (should show v18+)
   - Verify: `npm --version`

3. **Git** (optional, only needed to clone)
   - Download: https://git-scm.com/downloads

## 🚀 Installation Steps

### Option A: Downloaded ZIP file

If you downloaded the project as a ZIP:

```powershell
# Extract the ZIP file first, then open PowerShell in that folder
cd path\to\Resume-Ranker
```

### Option B: Clone from GitHub

```powershell
git clone https://github.com/Sanjai-Kumar-B/Resume-Ranker.git
cd Resume-Ranker
```

## 🔧 Setup Backend

**Open PowerShell/Terminal in the project folder and run:**

```powershell
# Create a Python virtual environment
python -m venv .venv

# Activate the virtual environment
# For Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# For Windows Command Prompt:
.venv\Scripts\activate.bat

# For Mac/Linux:
source .venv/bin/activate

# Install all Python dependencies (THIS IS REQUIRED!)
pip install -r backend/requirements.txt
```

**What gets installed:**
- fastapi - Web framework
- uvicorn - Server
- scikit-learn - Machine learning
- pdfminer.six - PDF text extraction
- python-multipart - File uploads

## 🎨 Setup Frontend

**Open a NEW PowerShell/Terminal window and run:**

```powershell
# Navigate to frontend folder
cd Resume-Ranker/frontend

# Install all Node.js dependencies (THIS IS REQUIRED!)
npm install
```

**What gets installed:**
- react & react-dom - UI library
- vite - Build tool
- tailwindcss - Styling
- axios - HTTP requests
- And other dependencies (~194 packages)

## ▶️ Run the Application

### Terminal 1 - Start Backend

```powershell
# Make sure you're in the Resume-Ranker folder
# Make sure virtual environment is activated (you should see (.venv) in prompt)

python -m uvicorn backend.main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

✅ Backend is ready at http://localhost:8000

### Terminal 2 - Start Frontend

```powershell
# Navigate to frontend folder
cd Resume-Ranker/frontend

npm run dev
```

**Expected output:**
```
VITE v6.4.1  ready in 852 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

✅ Frontend is ready at http://localhost:5173

## 🧪 Test the Application

1. Open your browser and go to: **http://localhost:5173**

2. You should see the Resume Ranker AI interface with a purple gradient design

3. **Quick Test with Sample Data:**
   - Open `sample_data/job_description.txt` in Notepad
   - Copy all the text
   - Paste it into the "Job Description" box in the app
   - Click "Upload Resumes (PDF)" section
   - Drag and drop (or browse) the 5 PDF files from `sample_data/` folder
   - Click the "Rank Resumes" button
   - Wait 2-3 seconds
   - You should see 5 candidates ranked by match score!

**Expected Result:**
- Sarah Chen should be ranked #1 with ~90-95% match (green)
- Results displayed with color-coded progress bars

## 🛑 Stopping the Application

- Press `Ctrl+C` in both terminal windows to stop the servers
- To deactivate virtual environment: type `deactivate`

## 📦 Sharing the Project

### ❌ What NOT to share:
- `.venv/` folder (virtual environment - too large, everyone creates their own)
- `node_modules/` folder (npm packages - too large, everyone runs `npm install`)
- `__pycache__/` folders (Python cache files)

### ✅ What TO share:
- All source code files (`.py`, `.jsx`, `.js`, `.html`, `.css`)
- `backend/requirements.txt` (Python dependencies list)
- `frontend/package.json` (Node dependencies list)
- `sample_data/` folder (test data)
- `README.md` and `SETUP.md` (instructions)
- `.gitignore` file

### Best way to share:

**Option 1: GitHub (Recommended)**
- Already available at: https://github.com/Sanjai-Kumar-B/Resume-Ranker
- Your friend can clone it directly

**Option 2: ZIP file**
- Delete `.venv/` and `node_modules/` folders first (they're huge!)
- Zip the remaining project folder
- Share the ZIP
- Recipient must run the setup steps above

## 🔍 Troubleshooting

### Backend won't start
```powershell
# Check if Python is installed
python --version

# Check if virtual environment is activated
# You should see (.venv) at start of command prompt

# Reinstall dependencies
pip install -r backend/requirements.txt --force-reinstall
```

### Frontend won't start
```powershell
# Check if Node.js is installed
node --version
npm --version

# Delete node_modules and reinstall
cd frontend
Remove-Item -Recurse -Force node_modules
npm install
```

### "Permission denied" when activating virtual environment
```powershell
# Run PowerShell as Administrator, then run:
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again:
.\.venv\Scripts\Activate.ps1
```

### Port already in use
```powershell
# Find what's using port 8000 (backend)
netstat -ano | findstr :8000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F

# Or just change the port:
python -m uvicorn backend.main:app --reload --port 8001
# Then update frontend to use port 8001 in src/App.jsx
```

## 📞 Still Having Issues?

If you're still stuck:
1. Check that BOTH backend AND frontend are running
2. Check browser console (F12) for errors
3. Make sure you installed ALL dependencies
4. Try running on a different port
5. Check Windows Firewall isn't blocking ports 8000/5173

## ✅ Success Checklist

- [ ] Python 3.11+ installed
- [ ] Node.js 18+ installed
- [ ] Virtual environment created (`.venv` folder exists)
- [ ] Virtual environment activated (see `.venv` in prompt)
- [ ] Python dependencies installed (`pip install -r backend/requirements.txt`)
- [ ] Node dependencies installed (`npm install` in frontend folder)
- [ ] Backend running (Terminal 1 shows "Application startup complete")
- [ ] Frontend running (Terminal 2 shows "VITE v6.4.1 ready")
- [ ] Browser open at http://localhost:5173
- [ ] Can see the purple gradient UI
- [ ] Can upload PDFs and get ranked results

---

**Need help?** Create an issue on GitHub: https://github.com/Sanjai-Kumar-B/Resume-Ranker/issues
