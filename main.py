# Main Entry Point - Scalable Multi-Agent System with MCP Optimization
import os
from dotenv import load_dotenv
from crew import MarketCrew
from tools.mcp_context import mcp
import traceback


def main():
    load_dotenv()

    # Check if ANY of the supported LLM keys are present and valid
    has_openrouter = bool(os.getenv("OPENROUTER_API_KEY"))
    has_openai = os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "your_api_key_here"
    has_gemini = bool(os.getenv("GEMINI_API_KEY"))
    has_groq = bool(os.getenv("GROQ_API_KEY"))

    if not (has_openrouter or has_openai or has_gemini or has_groq):
        print("❌ Error: Please set OPENROUTER_API_KEY, GEMINI_API_KEY, GROQ_API_KEY, or OPENAI_API_KEY in the .env file.")
        return

    try:
        crew = MarketCrew()
        topic = "AI Market Trends 2026"

        print(f"🚀 Starting multi-agent analysis for: {topic}\n")
        print("=" * 60)

        result = crew.run(topic)

        print("\n" + "=" * 60)
        print("📄 FINAL REPORT")
        print("=" * 60 + "\n")
        print(result)

        print(f"\n✅ MCP Context Size: {len(mcp.shared_context)} items")
        print(f"📊 MCP Context Keys: {list(mcp.shared_context.keys())}")

    except Exception as e:
        print("\n--- ERROR DETAILS ---")
        traceback.print_exc()


if __name__ == "__main__":
    main()
