# FastAPI Backend - Production-Ready MCP-Powered Market Analyst API
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from crew import MarketCrew
from tools.mcp_context import mcp

load_dotenv()

app = FastAPI(title="MCP-Powered Market Analyst API")

crew = MarketCrew()


class AnalyzeRequest(BaseModel):
    topic: str


@app.post("/analyze")
async def analyze_market(request: AnalyzeRequest):
    """Analyze a market topic using the multi-agent crew with MCP optimization."""

    has_openrouter = bool(os.getenv("OPENROUTER_API_KEY"))
    has_openai = os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "your_api_key_here"
    has_gemini = bool(os.getenv("GEMINI_API_KEY"))
    has_groq = bool(os.getenv("GROQ_API_KEY"))

    if not (has_openrouter or has_openai or has_gemini or has_groq):
        raise HTTPException(
            status_code=500,
            detail="No LLM API key configured. Please set OPENROUTER_API_KEY, GEMINI_API_KEY, GROQ_API_KEY, or OPENAI_API_KEY in .env."
        )

    try:
        result = crew.run(request.topic)
        return {
            "report": result,
            "mcp_context_size": len(mcp.shared_context)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "MCP Market Analyst API"}
