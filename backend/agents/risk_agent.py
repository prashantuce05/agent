from crewai import Agent

risk_agent = Agent(
    role="Risk & Compliance Agent",
    goal="Prevent risky financial decisions",
    backstory="Responsible AI banking compliance specialist",
    verbose=True
)