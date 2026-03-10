import os
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq


def get_llm():
    """
    Returns the appropriate LangChain LLM based on available environment variables.
    Priority: OpenRouter (Z.AI) → Groq → Gemini → OpenAI
    """

    # Check for OpenRouter first (Z.AI - best reasoning, free tier)
    if os.getenv("OPENROUTER_API_KEY"):
        print("[LLM] Using OpenRouter (Z.AI GLM-4.5-Air)")
        return ChatOpenAI(
            model="z-ai/glm-4.5-air:free",
            openai_api_key=os.getenv("OPENROUTER_API_KEY"),
            openai_api_base="https://openrouter.ai/api/v1",
            default_headers={
                "HTTP-Referer": "https://github.com/Maniredii/Multi-Agent-System",
                "X-OpenRouter-Title": "MCP Multi-Agent Market Analyst",
            },
            temperature=0.3
        )

    # Check for Groq next (free & fast)
    elif os.getenv("GROQ_API_KEY"):
        print("[LLM] Using Groq (Llama-3)")
        return ChatGroq(
            model_name="llama-3.3-70b-versatile",
            groq_api_key=os.getenv("GROQ_API_KEY")
        )

    # Check for Gemini
    elif os.getenv("GEMINI_API_KEY"):
        print("[LLM] Using Google Gemini")
        return ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=os.getenv("GEMINI_API_KEY")
        )

    # Finally, check for OpenAI
    elif os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "your_api_key_here":
        print("[LLM] Using OpenAI")
        return ChatOpenAI(
            model="gpt-4o-mini",
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

    else:
        raise ValueError(
            "No valid API key found. Please set OPENROUTER_API_KEY, GROQ_API_KEY, "
            "GEMINI_API_KEY, or OPENAI_API_KEY in the .env file."
        )
