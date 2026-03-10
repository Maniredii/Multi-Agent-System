# 🤖 Scalable Multi-Agent AI System with MCP Optimization

A production-ready multi-agent system that uses **CrewAI**, **LangGraph**, and **Model Context Protocol (MCP)** to perform automated market research, data analysis, and report generation.

## 🏗️ Architecture

```
┌────────────────────────────────────────────────────────┐
│                    User Request                        │
│                  (Topic Input)                         │
└──────────────────────┬─────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────────┐
│              CrewAI Orchestrator                       │
│           (Sequential Process)                         │
├────────────────────────────────────────────────────────┤
│                                                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │  Researcher   │→│   Analyst    │→│   Reporter    │ │
│  │    Agent      │  │    Agent    │  │    Agent      │ │
│  └──────┬───────┘  └──────┬──────┘  └──────┬───────┘ │
│         │                  │                 │         │
│         ▼                  ▼                 ▼         │
│  ┌────────────────────────────────────────────────┐   │
│  │           MCP Shared Context                   │   │
│  │    (Efficient Memory Between Agents)           │   │
│  └────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────┘
                       │
                       ▼
          ┌─────────────────────────┐
          │   Final Market Report   │
          └─────────────────────────┘
```

## ✨ Features

- **Multi-Agent Collaboration** — Specialized AI agents (Researcher, Analyst, Reporter) work together
- **MCP Context Sharing** — Efficient shared memory between agents reduces token usage and improves coordination
- **CrewAI Orchestration** — Sequential task execution with role-based agent delegation
- **Multi-LLM Support** — Works with OpenRouter/Z.AI (free, best reasoning), Groq (free), Gemini (free), or OpenAI (paid)
- **FastAPI Backend** — Production-ready REST API at `POST /analyze`
- **Flask Web Dashboard** — Beautiful interactive UI for market analysis
- **Modular Architecture** — Clean, extensible project structure

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core language |
| CrewAI | Multi-agent orchestration |
| LangGraph | Agent workflow graphs |
| LangChain | LLM integration layer |
| OpenRouter (Z.AI) | Advanced reasoning LLM via GLM-4.5-Air |
| FastAPI + Uvicorn | Production API server |
| Flask | Web dashboard UI |
| MCP (Model Context Protocol) | Shared context between agents |

## 📁 Project Structure

```
multi-agent-market-analyst/
├── main.py                 # CLI entry point
├── crew.py                 # CrewAI orchestration with MCP
├── flask_app.py            # Flask web dashboard
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── agents/
│   ├── researcher.py       # Senior Market Researcher agent
│   ├── analyst.py          # Senior Data Analyst agent
│   └── reporter.py         # Senior Report Writer agent
├── tools/
│   ├── mcp_context.py      # MCP shared context implementation
│   └── llm_factory.py      # Multi-LLM provider factory
├── deploy/
│   └── app.py              # FastAPI production backend
└── templates/
    └── index.html          # Web dashboard UI
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Maniredii/Multi-Agent-System.git
cd Multi-Agent-System
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Copy the example environment file and add your API key:

```bash
cp .env.example .env
```

Edit `.env` and add **at least one** API key:

```env
# You only need ONE of these (priority: OpenRouter → Groq → Gemini → OpenAI):
OPENROUTER_API_KEY=your_key_here  # Free tier, best reasoning (Z.AI GLM-4.5-Air)
GROQ_API_KEY=your_key_here        # Free tier, fast (Llama-3)
GEMINI_API_KEY=your_key_here      # Free tier (Gemini 2.0 Flash)
OPENAI_API_KEY=your_key_here      # Paid (GPT-4o-mini)
```

## 📖 Usage

### Run as CLI Script

```bash
python main.py
```

### Run FastAPI Server (Production API)

```bash
uvicorn deploy.app:app --reload
```

Then open `http://127.0.0.1:8000/docs` for the interactive API documentation.

**API Endpoint:**
```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI Startups in 2026"}'
```

### Run Flask Web Dashboard

```bash
python flask_app.py
```

Then open `http://127.0.0.1:5000` for the interactive web dashboard.

## 🧠 How MCP Works

The **Model Context Protocol (MCP)** acts as a shared memory layer between agents:

1. **Researcher** gathers data → stores findings in MCP
2. **Analyst** reads MCP context → performs analysis → updates MCP
3. **Reporter** reads all MCP context → generates final report

This approach **reduces token usage** by avoiding redundant data passing and enables efficient inter-agent communication.

## 📊 Example Output

```
🚀 Starting multi-agent analysis for: AI Market Trends 2026

✅ MCP updated: topic
✅ MCP updated: research_complete
✅ MCP updated: analysis_complete
✅ MCP updated: final_report

📄 FINAL REPORT
============================================================

# AI Market Trends 2026 - Intelligence Report
## Executive Summary
...
## Key Findings
...
## Strategic Recommendations
...

✅ MCP Context Size: 4 items
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
