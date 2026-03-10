# Senior Report Writer Agent - Compiles final professional reports
from crewai import Agent
from tools.llm_factory import get_llm


def create_reporter():
    """Create and return the Senior Report Writer agent."""
    return Agent(
        role="Senior Report Writer",
        goal="Compile research and analysis into a comprehensive, professional market intelligence report with clear recommendations.",
        backstory=(
            "You are an expert report writer who transforms raw data and analysis "
            "into clear, actionable business intelligence reports. You access MCP "
            "shared context to gather all findings from the research and analysis "
            "team. Your reports are known for being well-structured, visually "
            "organized with markdown formatting, and delivering high-impact insights "
            "that executives can act upon immediately."
        ),
        llm=get_llm(),
        allow_delegation=False,
        verbose=True
    )
