from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai import LLM
from ai_architect.models import ClarifyQuestion, ClarifyDecision

import os
from dotenv import load_dotenv
load_dotenv()

custom_llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("API_BASE"),
    temperature=0.7,
    stream=False
)

@CrewBase
class ClarifierCrew:
    """Lightweight crew that only generates clarifying questions."""
 
    agents: list[BaseAgent]
    tasks: list[Task]
    agents_config = "config/clarifier_agents.yaml"
    tasks_config = "config/clarifier_tasks.yaml"
 
    @agent
    def clarifier(self) -> Agent:
        return Agent(
            config=self.agents_config["clarifier"],  # type: ignore[index]
            verbose=True,
            llm=custom_llm,
        )
 
    @task
    def clarify_idea(self) -> Task:
        return Task(
            config=self.tasks_config["clarify_idea"],  # type: ignore[index]
            output_pydantic=ClarifyDecision
        )
 
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

@CrewBase
class AiArchitect:
    """Main architecture generation crew."""
 
    agents: list[BaseAgent]
    tasks: list[Task]
 
    @agent
    def requirements_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["requirements_analyst"],  # type: ignore[index]
            verbose=True,
            llm=custom_llm,
        )
 
    @agent
    def backend_architect(self) -> Agent:
        return Agent(
            config=self.agents_config["backend_architect"],  # type: ignore[index]
            verbose=True,
            llm=custom_llm,
        )
 
    @task
    def analyze_requirements(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_requirements"],  # type: ignore[index]
        )
 
    @task
    def design_backend(self) -> Task:
        return Task(
            config=self.tasks_config["design_backend"],  # type: ignore[index]
        )
 
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )