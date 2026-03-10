# Flask Web Dashboard - Interactive UI for Multi-Agent Market Analyst
import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from crew import MarketCrew
from tools.mcp_context import mcp

load_dotenv()

app = Flask(__name__)
crew = MarketCrew()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    has_openrouter = bool(os.getenv("OPENROUTER_API_KEY"))
    has_openai = os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_API_KEY") != "your_api_key_here"
    has_gemini = bool(os.getenv("GEMINI_API_KEY"))
    has_groq = bool(os.getenv("GROQ_API_KEY"))

    if not (has_openrouter or has_openai or has_gemini or has_groq):
        return jsonify({
            "error": "No LLM API key configured. Please set GEMINI_API_KEY, GROQ_API_KEY, or OPENAI_API_KEY in .env."
        }), 500

    data = request.json
    topic = data.get("topic")

    if not topic:
        return jsonify({"error": "Topic is required"}), 400

    try:
        print(f"🚀 Starting multi-agent analysis for: {topic}")
        result = crew.run(topic)
        return jsonify({
            "report": result,
            "mcp_context_size": len(mcp.shared_context)
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    print("🌐 Starting Flask Dashboard on http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
