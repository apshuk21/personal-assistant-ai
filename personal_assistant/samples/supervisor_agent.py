"""Runnable example coordinating calendar scheduling and email."""

from dotenv import load_dotenv

from personal_assistant.helpers.agent_runner import get_sample_query, run_agent


def main() -> None:
    """Run the supervisor with a combined calendar and email request."""
    load_dotenv()
    run_agent(
        agent_type="supervisor",
        query=get_sample_query("schedule_meeting_and_email"),
        model_name="openai/gpt-oss-20b",
        model_provider="groq",
    )


if __name__ == "__main__":
    main()
