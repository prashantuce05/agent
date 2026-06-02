from dataclasses import dataclass
from typing import List


@dataclass
class Agent:
    role: str
    goal: str
    backstory: str = ""
    verbose: bool = False


@dataclass
class Task:
    description: str
    expected_output: str
    agent: Agent


class Crew:
    def __init__(self, agents: List[Agent], tasks: List[Task], verbose: bool = False):
        self.agents = agents
        self.tasks = tasks
        self.verbose = verbose

    def kickoff(self):
        # Minimal behavior: return a summarized string of task descriptions
        outputs = []
        for t in self.tasks:
            outputs.append(f"{t.agent.role}: {t.expected_output}")
        return " | ".join(outputs)
