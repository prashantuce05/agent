from crewai import Agent


execution_agent = Agent(
    role="Execution Agent",
    goal="Execute approved transactions and record outcomes",
    backstory="Performs transfers and bill payments via banking tools",
    verbose=True
)
