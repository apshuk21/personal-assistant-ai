from langchain.agents import create_agent

from personal_assistant.models.get_llm import get_model
from personal_assistant.prompts.agent_prompts import agent_prompts
from personal_assistant.tools.send_email import send_email


def build_email_agent(model_name: str, model_provider: str = "openai"):
    """Build the email agent on demand, after configuring provider credentials."""
    return create_agent(
        get_model(model_name, model_provider=model_provider),
        tools=[send_email],
        system_prompt=agent_prompts["email_agent"],
    )
