# Multi-Agent Crew Orchestration using CrewAI + MCP Context
from crewai import Crew, Task, Process
from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.reporter import create_reporter
from tools.mcp_context import mcp


class MarketCrew:
    """
    Orchestrates a team of AI agents (Researcher, Analyst, Reporter)
    using CrewAI's sequential process with MCP shared context.
    """

    def __init__(self):
        self.researcher = create_researcher()
        self.analyst = create_analyst()
        self.reporter = create_reporter()

    def run(self, topic):
        """Execute the full multi-agent market analysis pipeline."""

        # Clear previous MCP context for a fresh run
        mcp.clear()
        mcp.update("topic", topic)

        # Task 1: Researcher gathers data → updates MCP
        research_task = Task(
            description=(
                f"Research the latest market trends, key players, emerging technologies, "
                f"market size, growth rates, and relevant statistics about: {topic}. "
                f"Provide comprehensive findings backed by data points and specific numbers."
            ),
            expected_output=(
                "A detailed research report covering: market overview, key trends, "
                "major players, market size and growth projections, emerging technologies, "
                "and relevant statistics with specific data points."
            ),
            agent=self.researcher
        )

        # Task 2: Analyst reads research → performs deep analysis
        analysis_task = Task(
            description=(
                f"Analyze the research findings about {topic}. Identify key patterns, "
                f"perform a SWOT analysis, assess opportunities and threats, evaluate "
                f"the competitive landscape, and provide strategic insights and forecasts."
            ),
            expected_output=(
                "A thorough analysis including: SWOT analysis, competitive landscape assessment, "
                "identified patterns and trends, risk assessment, opportunity analysis, "
                "and strategic recommendations with supporting data."
            ),
            agent=self.analyst
        )

        # Task 3: Reporter compiles everything → writes final report
        report_task = Task(
            description=(
                f"Create a comprehensive, professional market intelligence report about {topic}. "
                f"Use the research data and analysis provided by your team. Structure the report "
                f"with an executive summary, key findings, detailed analysis, market outlook, "
                f"and actionable recommendations. Use proper markdown formatting."
            ),
            expected_output=(
                "A polished, professional market intelligence report in markdown format with: "
                "executive summary, key findings, market analysis, SWOT summary, "
                "competitive landscape, market outlook, and strategic recommendations."
            ),
            agent=self.reporter
        )

        # Assemble and run the Crew
        crew = Crew(
            agents=[self.researcher, self.analyst, self.reporter],
            tasks=[research_task, analysis_task, report_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff(inputs={"topic": topic})

        # Store final results in MCP shared context
        mcp.update("research_complete", "true")
        mcp.update("analysis_complete", "true")
        mcp.update("final_report", str(result))

        return str(result)
