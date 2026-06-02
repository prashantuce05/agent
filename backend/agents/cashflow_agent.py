from crewai import Agent

cashflow_agent = Agent(
    role="Cash Flow Optimization Agent",
    goal="Optimize customer liquidity and prevent overdrafts",
    backstory="Expert AI financial planner for retail banking",
    verbose=True
)