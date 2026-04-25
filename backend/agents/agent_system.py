from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from config import HF_API_KEY
import os

# Set the API token for Hugging Face
os.environ["HUGGINGFACEHUB_API_TOKEN"] = HF_API_KEY or ""

def get_agent():
    # Using Phi-3-mini which is lightweight and capable
    llm = HuggingFaceEndpoint(
        repo_id="microsoft/Phi-3-mini-4k-instruct",
        task="text-generation",
        max_new_tokens=512,
        do_sample=False,
    )
    chat_model = ChatHuggingFace(llm=llm)

    @tool
    def skill_advisor(query: str) -> str:
        """Provides advice on which skills to learn based on current market trends."""
        return "Based on your resume, you should focus on learning Cloud Computing (AWS/Azure), Docker, and Kubernetes to improve your backend profile."

    @tool
    def interview_coach(query: str) -> str:
        """Provides tips and coaching for technical and behavioral interviews."""
        return "Your interview prep should include practicing System Design patterns and solving LeetCode medium problems related to Linked Lists and Trees."

    tools = [skill_advisor, interview_coach]

    return create_react_agent(
        model=chat_model,
        tools=tools,
        prompt="You are an expert AI Career Copilot. You help users analyze their resumes, suggest skills, and provide interview coaching."
    )
