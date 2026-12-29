from langchain.agents import create_agent
from personal_assistant.models.get_llm import get_model
from personal_assistant.tools.create_calendar_event import create_calendar_event
from personal_assistant.tools.get_available_time_slots import get_available_time_slots
from personal_assistant.prompts.calendar_agent_prompt import CALENDAR_AGENT_PROMPT


def build_calendar_agent(model_name: str, model_provider: str = "openai"):
    """Build the calendar agent on demand, after configuring provider credentials."""
    return create_agent(
        get_model(model_name, model_provider=model_provider),
        tools=[create_calendar_event, get_available_time_slots],
        system_prompt=CALENDAR_AGENT_PROMPT,
    )
