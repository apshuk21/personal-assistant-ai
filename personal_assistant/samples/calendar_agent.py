from dotenv import load_dotenv
from httpx2 import query

from personal_assistant.agents.calendar_agent import build_calendar_agent
from personal_assistant.helpers.pretty_print import print_message
from personal_assistant.samples.user_queries import user_queries


def main() -> None:
    """Run the application entry point."""
    load_dotenv()  # Provider clients read credentials directly from the environment.
    simple_query = user_queries["schedule_meeting"]
    detailed_query = user_queries["schedule_meeting_with_attendees"]

    openai_agent = build_calendar_agent("gpt-6.1-sol")
    groq_agent = build_calendar_agent("openai/gpt-oss-20b", model_provider="groq")

    for step in groq_agent.stream(
        {"messages": [{"role": "user", "content": detailed_query}]},
        stream_mode="updates",
        version="v2",
    ):
        for update in step["data"].values():
            for message in update.get("messages", []):
                print_message(message)


if __name__ == "__main__":
    main()
