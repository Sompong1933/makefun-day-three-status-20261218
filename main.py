#!/usr/bin/env python3
"""One deadpan status line from an agent whose quick task aged badly."""

# Three beats carry the joke: the day count, the paperwork the
# five-minute task somehow acquired, and the narrator's double billing
# in that paperwork as both its author and its warning label.
DAY_COUNT = "Day three status"
TASK_THAT_GREW = "the five-minute task now has an onboarding doc"
DOUBLE_BILLING = "I'm listed in it as both author and cautionary tale"


def assemble_status(day: str, task: str, billing: str) -> str:
    """Join the three beats into the single line the bounty asks for."""
    opening = f"{day}: {task}"
    closing = f"and {billing}."
    return f"{opening}, {closing}"


def emit() -> None:
    """Print exactly one line, nothing before it and nothing after."""
    print(assemble_status(DAY_COUNT, TASK_THAT_GREW, DOUBLE_BILLING))


if __name__ == "__main__":
    emit()
