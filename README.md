# 🚀 AI Career Copilot

> An AI-powered SaaS application for **resume analysis**, **ATS scoring**, **job matching**, and **voice-assisted interview preparation** — built with FastAPI, LangChain, LangGraph, React, and FAISS.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?logo=fastapi)
![React](https://img.shields.io/badge/React-18.2-61DAFB?logo=react)
![LangChain](https://img.shields.io/badge/LangChain-Agents-orange)
![LangGraph](https://img.shields.io/badge/LangGraph-Workflows-purple)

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
└── .env                        # Environment variables (DO NOT commit secrets)
```

---

## ⚙️ Prerequisites

Make sure the following are installed before running the project:

- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **Node.js 18+** and **npm** — [Download](https://nodejs.org/)
- **Git** — [Download](https://git-scm.com/)
- **MongoDB** *(optional)* — [Download](https://www.mongodb.com/try/download/community) — History saving requires MongoDB; the app works without it.

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/Umanagalla27/ai-career-copilot.git
cd ai-career-copilot
```

### 2. Configure Environment Variables

Create a `.env` file in the **root** of the project (copy from the example below):

```env
HF_API_KEY=your_huggingface_api_token_here
SERPAPI_KEY=your_serpapi_key_here
MONGO_URI=mongodb://localhost:27017/ai_career
JWT_SECRET=your_strong_random_secret_here
```

> **Where to get API keys:**
> - `HF_API_KEY` → [HuggingFace Settings → Access Tokens](https://huggingface.co/settings/tokens)
> - `SERPAPI_KEY` → [SerpAPI Dashboard](https://serpapi.com/dashboard) (100 free searches/month)
> - `MONGO_URI` → Local MongoDB or [MongoDB Atlas](https://www.mongodb.com/atlas) free cluster
> - `JWT_SECRET` → Any random string (e.g., run `python -c "import secrets; print(secrets.token_hex(32))"`)

---

## 🐍 Backend Setup

```bash
# Navigate to the backend folder
cd backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# Install all Python dependencies
pip install -r requirements.txt

# Download the spaCy English language model (required for resume parsing)
python -m spacy download en_core_web_sm

# Start the backend server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

✅ Backend will be running at: **http://localhost:8000**  
📚 Interactive API docs: **http://localhost:8000/docs**

---

## ⚛️ Frontend Setup

Open a **new terminal window**, then:

```bash
# Navigate to the frontend folder
cd frontend

# Install Node.js dependencies
npm install

# Start the development server
npm start
```

✅ Frontend will be running at: **http://localhost:3000**

---

## 🔑 Environment Variables Reference

| Variable | Required | Description |
|---|---|---|
| `HF_API_KEY` | ✅ Yes | HuggingFace API token for the LLM agent (Phi-3-mini) |
| `SERPAPI_KEY` | ⚠️ Optional | SerpAPI key for live Google Jobs fetching |
| `MONGO_URI` | ⚠️ Optional | MongoDB URI for history persistence |
| `JWT_SECRET` | ✅ Yes | Secret key for signing JWT tokens |

> **Note:** The app runs without MongoDB and SerpAPI — it will use mock data for jobs and skip history saving gracefully.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Redirects to interactive API docs |
| `POST` | `/analyze` | Upload resume (PDF/DOCX/TXT) for full analysis |
| `POST` | `/voice` | Submit voice interview answer for AI feedback |
| `POST` | `/register` | Register a new user account |
| `POST` | `/login` | Login and receive a JWT token |

### Example: Analyze Resume

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@your_resume.pdf"
```

**Response:**
```json
{
  "skills": ["Python", "Django", "AWS", "Machine Learning"],
  "jobs": ["Senior Python Developer - Google", "ML Engineer - OpenAI"],
  "ats_score": 78,
  "ai": "Your resume shows strong Python backend skills. Consider adding Kubernetes and system design experience to target senior roles.",
  "workflow": {"resume": "parsed", "jobs": "matched", "interview": "done"}
}
```

---

## 🧪 How to Use

1. **Open the app** at `http://localhost:3000`
2. **Upload your resume** — supports `.pdf`, `.docx`, and `.txt` formats
3. **Click "🚀 Analyze Resume"** and wait for the AI to process it (10–30 seconds)
4. **View your results:**
   - 📌 Extracted skills tagged with color badges
   - 📊 ATS compatibility score (0–100) with bar chart
   - 💼 Matched job opportunities (live + RAG-matched)
   - 🤖 AI career strategy from the LangGraph multi-agent workflow
5. **Practice interviews** — click "🎤 Start Interview" and speak your answer
6. **Receive AI feedback** on your communication and STAR method usage

---

## 🐳 Docker Deployment

```bash
# Build the backend Docker image
cd backend
docker build -t ai-career-copilot-backend .

# Run the container
docker run -p 8000:8000 \
  -e HF_API_KEY=your_key \
  -e SERPAPI_KEY=your_key \
  -e MONGO_URI=mongodb://host.docker.internal:27017/ai_career \
  -e JWT_SECRET=your_secret \
  ai-career-copilot-backend
```

---

## 🔧 Troubleshooting

### ❌ "Failed to analyze resume. Make sure the backend is running."
- Ensure the backend is running on port 8000: `uvicorn main:app --port 8000`
- Check if there are any Python errors in the backend terminal
- Make sure CORS is not blocked — the backend allows all origins by default

### ❌ MongoDB connection errors
- The app works **without MongoDB** — history saving is optional
- To enable MongoDB: [Install MongoDB Community](https://www.mongodb.com/try/download/community) and start the service

### ❌ spaCy model not found
```bash
python -m spacy download en_core_web_sm
```

### ❌ HuggingFace rate limit warnings
- Get a free HuggingFace token from [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
- Add it to `.env` as `HF_API_KEY=hf_your_token_here`

### ❌ Frontend not connecting to backend
- Ensure backend is on port `8000` and frontend on port `3000`
- Check `frontend/src/services/api.js` — API base URL is `http://localhost:8000`

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|---|---|
| **FastAPI** | High-performance REST API framework |
| **LangChain** | LLM orchestration and tool calling |
| **LangGraph** | Stateful multi-agent workflow graphs |
| **FAISS** | Vector similarity search for RAG |
| **HuggingFace** | Embeddings (all-MiniLM-L6-v2) + LLM (Phi-3-mini) |
| **spaCy** | NLP-based skill extraction from resume text |
| **MongoDB** | History persistence (optional) |
| **pymongo** | MongoDB Python driver |
| **python-jose** | JWT token creation and verification |
| **passlib** | bcrypt password hashing |
| **SerpAPI** | Google Jobs API for live job listings |

### Frontend
| Technology | Purpose |
|---|---|
| **React 18** | UI component framework |
| **Chart.js + react-chartjs-2** | ATS score visualization |
| **Web Speech API** | Browser-native voice recognition |
| **Vanilla CSS** | Custom glassmorphism dark theme |
| **Google Fonts (Outfit)** | Modern typography |

---

## 📁 Key Files

| File | Description |
|---|---|
| `backend/main.py` | All FastAPI routes and startup logic |
| `backend/agents/agent_system.py` | LangChain ReAct agent with career coaching tools |
| `backend/agents/langgraph_flow.py` | LangGraph 3-step career workflow |
| `backend/rag/pipeline.py` | FAISS vector store for semantic job matching |
| `frontend/src/App.js` | Main React app with resume upload flow |
| `frontend/src/components/ATSChart.js` | Bar chart for ATS score display |
| `frontend/src/components/VoiceInterview.js` | Voice interview practice component |
| `data/jobs.txt` | Job descriptions used to build the vector database |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes and commit: `git commit -m "feat: add your feature"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## 📄 License

This project is open-source. Feel free to use and modify it for your own projects.

---

## 👩‍💻 Author

**Uma Nagalla**  
GitHub: [@Umanagalla27](https://github.com/Umanagalla27)
