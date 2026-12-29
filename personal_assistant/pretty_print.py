"""Reusable terminal rendering for LangChain messages."""

from langchain_core.messages import BaseMessage
from rich.console import Console
from rich.json import JSON
from rich.markdown import Markdown
from rich.panel import Panel

_console = Console()


def print_message(message: BaseMessage, *, console: Console | None = None) -> None:
    """Render message text and tool calls, optionally using a custom console."""
    output = console if console is not None else _console
    if message.text:
        output.print(
            Panel(
                Markdown(message.text),
                title=f"{message.type.upper()} MESSAGE",
                border_style="cyan",
            )
        )
    for tool_call in getattr(message, "tool_calls", []):
        output.print(
            Panel(
                JSON.from_data(tool_call),
                title="TOOL CALL",
                border_style="yellow",
            )
        )
