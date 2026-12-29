"""Supervisor agent coordinating calendar and email specialists."""

from langchain.agents import create_agent

from personal_assistant.models.get_llm import get_model
from personal_assistant.prompts.agent_prompts import agent_prompts
from personal_assistant.tools.manage_email import manage_email
from personal_assistant.tools.schedule_event import schedule_event


def build_supervisor_agent(model_name: str, model_provider: str = "openai"):
    """Build the supervisor on demand, after configuring provider credentials."""
    return create_agent(
        get_model(model_name, model_provider=model_provider),
        tools=[schedule_event, manage_email],
        system_prompt=agent_prompts["supervisor_agent"],
    )
