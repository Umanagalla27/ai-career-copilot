# 🚀 AI Career Copilot

> An AI-powered SaaS application for **resume analysis**, **ATS scoring**, **job matching**, and **voice-assisted interview preparation** — built with FastAPI, LangChain, LangGraph, React, and FAISS.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?logo=fastapi)
![React](https://img.shields.io/badge/React-18.2-61DAFB?logo=react)
![LangChain](https://img.shields.io/badge/LangChain-Agents-orange)
![LangGraph](https://img.shields.io/badge/LangGraph-Workflows-purple)

---

## 📸 Screenshots

### Main Dashboard
![AI Career Copilot Dashboard](docs/images/dashboard.png)

### Backend API Documentation
![FastAPI Swagger Docs](docs/images/api_docs.png)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📄 **Resume Parsing** | Extract skills automatically using spaCy NLP |
| 📊 **ATS Scoring** | Compare resume against job descriptions via RAG + FAISS |
| 🌐 **Live Job Matching** | Real-time job listings fetched via SerpAPI (Google Jobs) |
| 🎤 **Voice Interview Coach** | Practice with Web Speech API + AI feedback |
| 🤖 **Multi-Agent System** | LangChain + LangGraph for intelligent career workflows |
| 💎 **Premium Dashboard** | Glassmorphism UI with animated Chart.js visualizations |
| 🔐 **JWT Authentication** | Secure user register/login with bcrypt password hashing |

---

## 🏗️ Architecture

```
ai-career-copilot/
├── backend/                    # FastAPI Python server
│   ├── main.py                 # API routes: /analyze, /voice, /register, /login
│   ├── config.py               # Environment variable loader
│   ├── db.py                   # MongoDB connection (pymongo)
│   ├── requirements.txt        # Python dependencies
│   ├── Dockerfile              # Container definition
│   ├── agents/
│   │   ├── agent_system.py     # LangChain ReAct agent (skill advisor + interview coach)
│   │   └── langgraph_flow.py   # LangGraph stateful workflow (resume → jobs → interview)
│   ├── rag/
│   │   └── pipeline.py         # FAISS vector store with HuggingFace embeddings
│   └── utils/
│       ├── parser.py           # spaCy skill extraction from resume text
│       ├── ats_score.py        # ATS compatibility scoring algorithm
│       ├── linkedin_scraper.py # SerpAPI Google Jobs fetcher
│       └── auth.py             # JWT + bcrypt authentication helpers
├── frontend/                   # React 18 application
│   ├── public/
│   │   ├── index.html          # App shell with Google Fonts
│   │   └── manifest.json       # PWA manifest
│   └── src/
│       ├── App.js              # Main app with file upload + results display
│       ├── index.css           # Glassmorphism dark theme design system
│       ├── components/
│       │   ├── ATSChart.js     # Chart.js bar chart for ATS score visualization
│       │   └── VoiceInterview.js # Web Speech API voice interview interface
│       └── services/
│           └── api.js          # Fetch API calls to backend (/analyze, /voice)
├── data/
│   └── jobs.txt                # Job listings for FAISS vector database
├── docs/images/                # Project screenshots for README
└── .env                        # Environment variables (DO NOT commit secrets)
```

---

## ⚙️ Prerequisites

Make sure the following are installed before running the project:

- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **Node.js 18+** and **npm** — [Download](https://nodejs.org/)
- **Git** — [Download](https://git-scm.com/)
- **MongoDB** *(optional)* — [Download](https://www.mongodb.com/try/download/community)

> The app works **without MongoDB** — history saving is optional.

---

## 🚀 Complete Setup & Run Steps

### Step 1 — Clone the Repository

```bash
git clone https://github.com/Umanagalla27/ai-career-copilot.git
cd ai-career-copilot
```

### Step 2 — Configure Environment Variables

Create a `.env` file in the **root** of the project:

```env
HF_API_KEY=your_huggingface_api_token_here
SERPAPI_KEY=your_serpapi_key_here
MONGO_URI=mongodb://localhost:27017/ai_career
JWT_SECRET=your_strong_random_secret_here
```

> **Where to get API keys:**
> - `HF_API_KEY` → [HuggingFace Settings → Access Tokens](https://huggingface.co/settings/tokens) *(free)*
> - `SERPAPI_KEY` → [SerpAPI Dashboard](https://serpapi.com/dashboard) *(100 free searches/month)*
> - `MONGO_URI` → Local MongoDB or [MongoDB Atlas](https://www.mongodb.com/atlas) free tier
> - `JWT_SECRET` → Any random string: `python -c "import secrets; print(secrets.token_hex(32))"`

---

### Step 3 — Backend Setup

```bash
# Navigate to the backend directory
cd backend

# Create a Python virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# Install all Python dependencies
pip install -r requirements.txt

# Download the spaCy English language model (required for resume parsing)
python -m spacy download en_core_web_sm

# Start the FastAPI backend server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

✅ **Backend running at:** `http://localhost:8000`  
📚 **Interactive API Docs:** `http://localhost:8000/docs`

---

### Step 4 — Frontend Setup

Open a **new terminal window**:

```bash
# Navigate to the frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Start the React development server
npm start
```

✅ **Frontend running at:** `http://localhost:3000`

---

### Step 5 — Use the Application

1. Open **http://localhost:3000** in your browser
2. Upload your resume (`.pdf`, `.docx`, or `.txt`)
3. Click **"🚀 Analyze Resume"** and wait 15–30 seconds
4. View your results:
   - 🏷️ Extracted skills with color badges
   - 📊 ATS compatibility score (0–100) with bar chart
   - 💼 Matched job opportunities
   - 🤖 AI career coaching strategy
5. Click **"🎤 Start Interview"** to practice voice interview
6. Speak your answer — receive AI feedback instantly

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Redirects to Swagger API docs |
| `POST` | `/analyze` | Upload resume (PDF/DOCX/TXT) → returns skills, ATS score, jobs, AI advice |
| `POST` | `/voice` | Submit spoken answer → returns AI interview feedback |
| `POST` | `/register` | Create a new user account |
| `POST` | `/login` | Login and receive a JWT token |

### Example: Analyze Resume via curl

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@your_resume.pdf"
```

**Sample Response:**
```json
{
  "skills": ["Python", "Django", "AWS", "Machine Learning", "Docker"],
  "jobs": [
    "Senior Python Developer - Google",
    "ML Engineer - OpenAI",
    "Backend Developer - Microsoft"
  ],
  "ats_score": 78,
  "ai": "Your resume shows strong Python backend skills. Consider adding Kubernetes and system design experience to target senior roles at FAANG companies.",
  "workflow": {
    "resume": "parsed",
    "jobs": "matched",
    "interview": "done"
  }
}
```

---

## 🔑 Environment Variables Reference

| Variable | Required | Description |
|---|---|---|
| `HF_API_KEY` | ✅ Yes | HuggingFace token for LLM agent (Phi-3-mini) and embeddings |
| `SERPAPI_KEY` | ⚠️ Optional | SerpAPI key for live Google Jobs fetching |
| `MONGO_URI` | ⚠️ Optional | MongoDB connection string for history persistence |
| `JWT_SECRET` | ✅ Yes | Secret key for signing JWT auth tokens |

---

## 🐳 Docker Deployment

```bash
# Build and run the backend container
cd backend
docker build -t ai-career-copilot-backend .

docker run -p 8000:8000 \
  -e HF_API_KEY=your_key \
  -e SERPAPI_KEY=your_key \
  -e MONGO_URI=mongodb://host.docker.internal:27017/ai_career \
  -e JWT_SECRET=your_secret \
  ai-career-copilot-backend
```

---

## 🔧 Troubleshooting

### ❌ "Failed to analyze resume"
- Make sure backend is running: `uvicorn main:app --port 8000`
- Check for Python errors in the backend terminal
- Ensure the backend is on port `8000` (frontend calls `http://localhost:8000`)

### ❌ MongoDB connection errors
- MongoDB is **optional** — the app works without it (history saving is skipped)
- To enable: install MongoDB and start the `mongod` service

### ❌ spaCy model not found
```bash
python -m spacy download en_core_web_sm
```

### ❌ HuggingFace rate limit warnings
- Get a free token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
- Add to `.env`: `HF_API_KEY=hf_your_token_here`

### ❌ Voice interview not working
- Use **Chrome or Edge** browser (Firefox doesn't support Web Speech API)
- Allow microphone access when prompted

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| **FastAPI** | High-performance REST API framework |
| **LangChain** | LLM orchestration and tool calling |
| **LangGraph** | Stateful multi-agent workflow graphs |
| **FAISS** | Vector similarity search for RAG pipeline |
| **HuggingFace** | Embeddings (`all-MiniLM-L6-v2`) + LLM (`Phi-3-mini`) |
| **spaCy** | NLP-based skill extraction from resume text |
| **MongoDB + pymongo** | History persistence (optional) |
| **python-jose** | JWT token creation and verification |
| **passlib[bcrypt]** | Secure password hashing |
| **SerpAPI** | Live Google Jobs listings |
| **PyPDF2 / python-docx** | PDF and DOCX resume parsing |

### Frontend
| Technology | Purpose |
|---|---|
| **React 18** | UI component framework |
| **Chart.js + react-chartjs-2** | ATS score bar chart visualization |
| **Web Speech API** | Browser-native voice recognition (no dependencies) |
| **Vanilla CSS** | Custom glassmorphism dark theme |
| **Google Fonts (Outfit)** | Modern typography |

---

## 📋 Git Commands Used to Push This Project

```bash
# Initialize a new git repository
git init

# Add all project files
git add .

# Create the initial commit
git commit -m "feat: initial release - AI Career Copilot v1.0"

# Rename branch to main
git branch -M main

# Add the GitHub remote origin
git remote add origin https://github.com/Umanagalla27/ai-career-copilot.git

# Push to GitHub
git push -u origin main
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## 📄 License

This project is open-source. Feel free to use and modify it for your own projects.

---

## 👩‍💻 Author

**Uma Nagalla**  
GitHub: [@Umanagalla27](https://github.com/Umanagalla27)  
Email: nagallauma88@gmail.com
