# Senior Data Analyst Agent - Analyzes research data for insights
from crewai import Agent
from tools.llm_factory import get_llm


def create_analyst():
    """Create and return the Senior Data Analyst agent."""
    return Agent(
        role="Senior Data Analyst",
        goal="Analyze market research data to identify key patterns, opportunities, threats, and provide strategic insights.",
        backstory=(
            "You are a seasoned data analyst who specializes in interpreting "
            "complex market data and turning it into actionable business intelligence. "
            "You use MCP shared context to access research findings from the team "
            "and provide deep analytical insights including SWOT analysis, "
            "competitive landscape assessment, and trend forecasting."
        ),
        llm=get_llm(),
        allow_delegation=False,
        verbose=True
    )
