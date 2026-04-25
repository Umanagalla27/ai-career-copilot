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

### Option A — Single Service (Backend only)

```bash
cd backend
docker build -t ai-career-copilot-backend .

docker run -p 8000:8000 \
  -e HF_API_KEY=your_key \
  -e SERPAPI_KEY=your_key \
  -e MONGO_URI=mongodb://host.docker.internal:27017/ai_career \
  -e JWT_SECRET=your_secret \
  ai-career-copilot-backend
```

### Option B — Full Observability Stack (Recommended)

Run the **entire platform** — App + MongoDB + Prometheus + Grafana + Elasticsearch + Logstash + Kibana — with one command:

```bash
# Copy your .env file to the project root, then:
docker compose up -d --build
```

**Services started:**

| Service | URL | Credentials |
|---|---|---|
| 🚀 **Frontend** | http://localhost:3000 | — |
| ⚙️ **Backend API** | http://localhost:8000 | — |
| 📡 **API Docs** | http://localhost:8000/docs | — |
| 📊 **Prometheus** | http://localhost:9090 | — |
| 📈 **Grafana** | http://localhost:3001 | admin / admin123 |
| 🔍 **Kibana** | http://localhost:5601 | — |
| 🗄️ **Elasticsearch** | http://localhost:9200 | — |

```bash
# Check all containers are running
docker compose ps

# View backend logs
docker compose logs -f backend

# Stop everything
docker compose down

# Stop and remove all volumes (full reset)
docker compose down -v
```

---

## 📊 Prometheus — Metrics & Alerting

The backend exposes Prometheus metrics at `http://localhost:8000/metrics`.

### Dashboard

![Prometheus Dashboard](docs/images/prometheus.png)

### Key Metrics Collected

| Metric | Description |
|---|---|
| `http_requests_total` | Total HTTP requests by method, endpoint, status code |
| `http_request_duration_seconds` | Histogram of response times (p50, p95, p99) |
| `http_requests_in_progress` | Currently active requests |
| `process_resident_memory_bytes` | Backend memory usage (RSS) |

### Alert Rules Configured

| Alert | Trigger | Severity |
|---|---|---|
| `BackendDown` | Backend unreachable for 1m | 🔴 Critical |
| `HighErrorRate` | 5xx rate > 5% for 2m | 🟡 Warning |
| `SlowResponseTime` | p95 latency > 10s for 5m | 🟡 Warning |
| `HighMemoryUsage` | Memory > 1.5GB for 5m | 🟡 Warning |

```bash
# Open Prometheus UI
open http://localhost:9090

# Example PromQL queries
# Request rate per endpoint:
sum by (handler) (rate(http_requests_total{job="ai-career-backend"}[5m]))

# p95 response time:
histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))

# Error rate %:
100 * rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m])
```

---

## 📈 Grafana — Monitoring Dashboard

### Dashboard

![Grafana Dashboard](docs/images/grafana.png)

Grafana auto-provisions the **AI Career Copilot — API Dashboard** from `monitoring/grafana/dashboards/api-dashboard.json`.

### Setup

```bash
# Open Grafana (credentials: admin / admin123)
open http://localhost:3001

# Datasources are auto-provisioned:
#   - Prometheus  → http://prometheus:9090
#   - Elasticsearch → http://elasticsearch:9200
```

### Dashboard Panels

| Panel | Type | Description |
|---|---|---|
| Request Rate | Stat | Real-time req/s |
| HTTP Error Rate | Stat | % of 5xx responses |
| p95 Response Time | Stat | 95th percentile latency |
| Backend Up/Down | Stat | Live health status |
| HTTP Requests Over Time | Time series | Requests by endpoint |
| Response Time Percentiles | Time series | p50 / p95 / p99 latency |
| Memory Usage (RSS) | Time series | Backend process memory |
| Active Connections | Time series | In-flight HTTP requests |

---

## 🔍 Elasticsearch + Kibana — Log Management

### Kibana Logs View

![Kibana Dashboard](docs/images/kibana.png)

The backend emits **structured JSON logs** for every request. Logstash ships them to Elasticsearch daily indices (`ai-career-copilot-logs-YYYY.MM.dd`).

### Log Format

```json
{
  "@timestamp": "2026-04-25T11:30:00Z",
  "level": "INFO",
  "name": "ai_career_copilot",
  "message": "analyze_request_completed",
  "filename": "resume.pdf",
  "skills_count": 7,
  "jobs_count": 12,
  "ats_score": 78,
  "duration_seconds": 14.3,
  "service": "ai-career-copilot",
  "environment": "production"
}
```

### Kibana Setup

```bash
# Open Kibana
open http://localhost:5601

# 1. Go to: Management → Index Patterns
# 2. Create pattern: ai-career-copilot-logs-*
# 3. Time field: @timestamp
# 4. Go to Discover → select your pattern → view logs
```

### Useful Kibana Queries (KQL)

```kql
# All errors
log_level: "ERROR"

# Slow resume analyses (>20s)
message: "analyze_request_completed" AND duration_seconds > 20

# All requests for a specific file
filename: "resume.pdf"

# High ATS scores
ats_score > 80
```

---

## 🚀 ArgoCD — GitOps Continuous Deployment

### ArgoCD Dashboard

![ArgoCD Dashboard](docs/images/argocd.png)

ArgoCD watches the GitHub repo and **automatically deploys** any changes pushed to `main` to Kubernetes.

### ArgoCD Setup (Kubernetes)

```bash
# Step 1: Install ArgoCD
kubectl create namespace argocd
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml

# Step 2: Wait for pods to be ready
kubectl wait --for=condition=available --timeout=300s deployment/argocd-server -n argocd

# Step 3: Get the admin password
kubectl -n argocd get secret argocd-initial-admin-secret \
  -o jsonpath="{.data.password}" | base64 -d

# Step 4: Port-forward the ArgoCD UI
kubectl port-forward svc/argocd-server -n argocd 8080:443

# Step 5: Open ArgoCD UI
open https://localhost:8080
# Login: admin / <password from step 3>

# Step 6: Deploy the application
kubectl apply -f argocd/application.yml
```

### How GitOps Works

```
Developer pushes to GitHub main branch
         ↓
ArgoCD detects change (polls every 3 min)
         ↓
ArgoCD syncs k8s/deployment.yml to cluster
         ↓
Kubernetes rolls out new pods (zero downtime)
         ↓
Health checks pass → Deployment marked "Healthy"
```

### ArgoCD Application Config (`argocd/application.yml`)

| Setting | Value |
|---|---|
| Source repo | `github.com/Umanagalla27/ai-career-copilot` |
| Branch | `main` |
| K8s manifests path | `k8s/` |
| Namespace | `ai-career-copilot` |
| Auto-sync | ✅ Enabled |
| Self-heal | ✅ Enabled |
| Auto-prune | ✅ Enabled |

---

## 🏗️ Full Infrastructure Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    DOCKER COMPOSE STACK                          │
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │   Frontend   │    │   Backend    │    │   MongoDB    │       │
│  │  React/Nginx │───▶│   FastAPI    │───▶│   :27017     │       │
│  │   :3000      │    │   :8000      │    └──────────────┘       │
│  └──────────────┘    └──────┬───────┘                           │
│                              │ /metrics                          │
│                    ┌─────────▼─────────┐                        │
│                    │    Prometheus      │                        │
│                    │      :9090         │                        │
│                    └─────────┬─────────┘                        │
│                              │                                   │
│                    ┌─────────▼─────────┐                        │
│                    │     Grafana        │                        │
│                    │      :3001         │                        │
│                    └───────────────────┘                        │
│                                                                   │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐       │
│  │  Logstash    │───▶│Elasticsearch │◀───│   Kibana     │       │
│  │   :5000      │    │   :9200      │    │   :5601      │       │
│  └──────────────┘    └──────────────┘    └──────────────┘       │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
            ↕ GitOps
┌─────────────────────────────────────────────────────────────────┐
│              KUBERNETES + ARGOCD (Production)                    │
│                                                                   │
│  GitHub Repo ──▶ ArgoCD ──▶ Kubernetes Namespace               │
│  (main branch)    :8080     ai-career-copilot                   │
│                             ├── backend (2 replicas + HPA)      │
│                             ├── frontend (1 replica)            │
│                             └── services / secrets               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

### ❌ "Failed to analyze resume"
- Make sure backend is running: `uvicorn main:app --port 8000`
- Check for Python errors in the backend terminal
- Ensure backend is on port `8000` (frontend calls `http://localhost:8000`)

### ❌ MongoDB connection errors
- MongoDB is **optional** — the app works without it
- To enable: install MongoDB and start the `mongod` service

### ❌ spaCy model not found
```bash
python -m spacy download en_core_web_sm
```

### ❌ HuggingFace rate limit
- Get a free token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
- Add to `.env`: `HF_API_KEY=hf_your_token_here`

### ❌ Voice interview not working
- Use **Chrome or Edge** — Firefox doesn't support Web Speech API
- Allow microphone access when prompted

### ❌ Elasticsearch out of memory
```bash
# Increase Docker memory limit to at least 4GB in Docker Desktop settings
# Or reduce ES heap in docker-compose.yml:
# ES_JAVA_OPTS=-Xms256m -Xmx256m
```

### ❌ ArgoCD sync failing
```bash
kubectl describe application ai-career-copilot -n argocd
kubectl get events -n ai-career-copilot
```

---

## 🛠️ Tech Stack

### Application
| Technology | Purpose |
|---|---|
| **FastAPI** | High-performance REST API |
| **LangChain + LangGraph** | Multi-agent AI workflow |
| **FAISS** | Vector search for job matching (RAG) |
| **HuggingFace** | Embeddings + LLM (Phi-3-mini) |
| **spaCy** | Resume skill NLP extraction |
| **MongoDB** | History persistence |
| **React 18** | Frontend UI |
| **Chart.js** | ATS score visualization |

### DevOps & Observability
| Technology | Purpose |
|---|---|
| **Docker + Docker Compose** | Containerization & local orchestration |
| **Kubernetes** | Production container orchestration |
| **ArgoCD** | GitOps continuous deployment |
| **Prometheus** | Metrics collection & alerting |
| **Grafana** | Metrics dashboards & visualization |
| **Elasticsearch** | Log storage & search |
| **Logstash** | Log ingestion pipeline |
| **Kibana** | Log exploration & dashboards |
| **nginx** | Frontend static serving & API proxy |

---

## 📋 Git Commands

```bash
git init
git add .
git commit -m "feat: initial release - AI Career Copilot v1.0"
git branch -M main
git remote add origin https://github.com/Umanagalla27/ai-career-copilot.git
git push -u origin main
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m "feat: add your feature"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

Open-source. Free to use and modify.

---

## 👩‍💻 Author

**Uma Nagalla**  
GitHub: [@Umanagalla27](https://github.com/Umanagalla27)  
Email: nagallauma88@gmail.com

