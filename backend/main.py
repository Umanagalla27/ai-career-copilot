from fastapi import FastAPI, UploadFile, File, Body, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from langchain_core.messages import HumanMessage
from utils.parser import extract_skills
from utils.ats_score import calculate_ats
from utils.linkedin_scraper import fetch_jobs
from utils.auth import hash_password, verify_password, create_token
from rag.pipeline import create_db, search
from agents.agent_system import get_agent
from agents.langgraph_flow import build_graph
from db import users, history
import io
import os


def extract_text_from_file(content: bytes, filename: str) -> str:
    """Extract plain text from PDF, DOCX, or TXT file bytes."""
    name = filename.lower()

    if name.endswith(".pdf"):
        try:
            import PyPDF2
            reader = PyPDF2.PdfReader(io.BytesIO(content))
            text = "\n".join(
                page.extract_text() or "" for page in reader.pages
            )
            if not text.strip():
                raise ValueError("No text extracted from PDF")
            return text
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"Could not read PDF: {e}")

    elif name.endswith(".docx"):
        try:
            import docx
            doc = docx.Document(io.BytesIO(content))
            return "\n".join(p.text for p in doc.paragraphs)
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"Could not read DOCX: {e}")

    else:
        # Plain text / .txt — try UTF-8 then fallback to latin-1
        try:
            return content.decode("utf-8")
        except UnicodeDecodeError:
            return content.decode("latin-1")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure data file exists or use a default list
data_path = os.path.join(os.path.dirname(__file__), "../data/jobs.txt")
if os.path.exists(data_path):
    jobs_data = open(data_path).readlines()
else:
    jobs_data = ["Python Developer", "Data Scientist", "Frontend Engineer", "Backend Engineer", "ML Engineer"]

db_vec = create_db(jobs_data)

try:
    agent = get_agent()
except Exception as e:
    print(f"Warning: Could not initialize agent: {e}")
    agent = None

graph = build_graph()

@app.get("/")
def read_root():
    return RedirectResponse(url='/docs')

@app.post("/register")
def register(user: dict):
    try:
        user["password"] = hash_password(user["password"])
        users.insert_one(user)
        return {"msg": "created"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {e}")

@app.post("/login")
def login(user: dict):
    try:
        u = users.find_one({"email": user["email"]})
        if u and verify_password(user["password"], u["password"]):
            return {"token": create_token({"email": u["email"]})}
        return {"error": "Invalid credentials"}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {e}")

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    text = extract_text_from_file(content, file.filename or "upload.txt")

    skills = extract_skills(text)
    jobs = search(db_vec, text)
    live = fetch_jobs("Software Engineer")

    ats = calculate_ats(text, jobs[0] if jobs else "")

    # Invoke the agent graph
    ai = "AI analysis unavailable — no API key configured."
    if agent is not None:
        try:
            res = agent.invoke({"messages": [HumanMessage(content=text)]})
            ai = res["messages"][-1].content
        except Exception as e:
            ai = f"Career tip: Focus on Python, Cloud, and System Design skills. ({e})"

    try:
        flow = graph.invoke({})
    except Exception:
        flow = {}

    try:
        history.insert_one({
            "skills": skills,
            "jobs": jobs,
            "ats": ats
        })
    except Exception as db_err:
        print(f"Warning: Could not save to history (MongoDB may be down): {db_err}")

    return {
        "skills": skills,
        "jobs": jobs + live,
        "ats_score": ats,
        "ai": ai,
        "workflow": flow
    }

@app.post("/voice")
def voice(data: dict = Body(...)):
    feedback = "Focus on communication clarity and structured answers using the STAR method."
    if agent is not None:
        try:
            res = agent.invoke({"messages": [HumanMessage(content=data["answer"])]})
            feedback = res["messages"][-1].content
        except Exception as e:
            feedback = f"Practice STAR method answers and review common behavioral questions. ({e})"
    return {"feedback": feedback}
