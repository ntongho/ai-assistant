from pydantic_ai import Agent

from .agents import run_tool_agent
from .tasks import AssistantResponse, answer_question
from .workflows import (
    ComplaintWorkflowResult,
    run_complaint_workflow,
)


def route_request(
    client,
    tool_agent: Agent,
    request: str,
) -> ComplaintWorkflowResult | str | AssistantResponse:
    """Route incoming requests to the appropriate handler."""

    parts = request.strip().split(maxsplit=1)

    if not parts:
        raise ValueError("Request cannot be empty.")

    command = parts[0].lower()
    message = parts[1].strip() if len(parts) > 1 else ""

    if command == "/complaint":
        if not message:
            raise ValueError("Please provide a customer complaint.")

        return run_complaint_workflow(client, message)

    if command in {"/calculate", "/knowledge"}:
        if not message:
            raise ValueError("Please provide a request.")

        return run_tool_agent(tool_agent, message)

    if command.startswith("/"):
        raise ValueError(f"Unknown command: {command}")

    return answer_question(client, request.strip())
