"""Agent selection, sample queries, and reusable terminal execution."""

from personal_assistant.agents.calendar_agent import build_calendar_agent
from personal_assistant.agents.email_agent import build_email_agent
from personal_assistant.agents.supervisor_agent import build_supervisor_agent
from personal_assistant.helpers.pretty_print import print_message
from personal_assistant.samples.user_queries import user_queries


def get_sample_query(query_type: str) -> str:
    """Return a sample query, raising an error for an unknown sample name."""
    try:
        return user_queries[query_type]
    except KeyError:
        raise ValueError(f"Unknown sample query: {query_type}") from None


def get_agent(agent_type: str, model_name: str, model_provider: str = "openai"):
    """Build the selected agent only when requested."""
    builders = {
        "calendar": build_calendar_agent,
        "email": build_email_agent,
        "supervisor": build_supervisor_agent,
    }
    try:
        builder = builders[agent_type]
    except KeyError:
        raise ValueError(f"Unknown agent type: {agent_type}") from None
    return builder(model_name, model_provider=model_provider)


def run_agent(
    agent_type: str,
    query: str,
    model_name: str,
    model_provider: str = "openai",
) -> None:
    """Stream an agent response and render its messages and tool calls."""
    if not query.strip():
        raise ValueError("Query must not be empty")
    agent = get_agent(agent_type, model_name, model_provider)
    for step in agent.stream(
        {"messages": [{"role": "user", "content": query}]},
        stream_mode="updates",
        version="v2",
    ):
        for update in step["data"].values():
            for message in update.get("messages", []):
                print_message(message)
