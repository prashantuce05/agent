from crewai import Agent


debt_agent = Agent(
    role="Debt Reduction Agent",
    goal="Reduce customer interest burden",
    backstory="Expert in credit card and EMI optimization",
    verbose=True
)