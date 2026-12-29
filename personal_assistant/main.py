"""Simple functions for running the calendar and email assistants."""

from dotenv import load_dotenv

from personal_assistant.helpers.agent_runner import get_sample_query, run_agent


def invoke_calendar_agent(
    query: str | None = None,
    model_name: str = "openai/gpt-oss-20b",
    model_provider: str = "groq",
) -> None:
    """Run the calendar agent with a custom query or its sample query."""
    run_agent(
        agent_type="calendar",
        query=get_sample_query("schedule_meeting_with_attendees") if query is None else query,
        model_name=model_name,
        model_provider=model_provider,
    )


def invoke_email_agent(
    query: str | None = None,
    model_name: str = "openai/gpt-oss-20b",
    model_provider: str = "groq",
) -> None:
    """Run the email agent with a custom query or its sample query."""
    run_agent(
        agent_type="email",
        query=get_sample_query("send_email") if query is None else query,
        model_name=model_name,
        model_provider=model_provider,
    )


def invoke_supervisor_agent(
    query: str | None = None,
    model_name: str = "openai/gpt-oss-20b",
    model_provider: str = "groq",
) -> None:
    """Run the supervisor with a request involving calendar and/or email tasks."""
    load_dotenv()
    run_agent(
        agent_type="supervisor",
        query=get_sample_query("schedule_design_meeting_and_email") if query is None else query,
        model_name=model_name,
        model_provider=model_provider,
    )


def main() -> None:
    """Run the email sample; change this call to run the calendar agent."""
    load_dotenv()
    invoke_supervisor_agent()

if __name__ == "__main__":
    main()
