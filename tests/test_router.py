import pytest

from ai_assistant import router
from ai_assistant.tasks import AssistantResponse


def test_router_sends_complaint_to_workflow(monkeypatch):
    expected_result = object()
    received = {}

    def fake_workflow(client, message):
        received["client"] = client
        received["message"] = message
        return expected_result

    monkeypatch.setattr(
        router,
        "run_complaint_workflow",
        fake_workflow,
    )

    client = object()
    tool_agent = object()

    result = router.route_request(
        client,
        tool_agent,
        "/complaint My gas delivery has not arrived.",
    )

    assert result is expected_result
    assert received["client"] is client
    assert received["message"] == "My gas delivery has not arrived."


@pytest.mark.parametrize(
    "command",
    ["/calculate", "/knowledge"],
)
def test_router_sends_tool_requests_to_agent(monkeypatch, command):
    expected_result = "Tool execution successful."
    received = {}

    def fake_tool_agent(agent, message):
        received["agent"] = agent
        received["message"] = message
        return expected_result

    monkeypatch.setattr(
        router,
        "run_tool_agent",
        fake_tool_agent,
    )

    tool_agent = object()

    result = router.route_request(
        object(),
        tool_agent,
        f"{command} Test request",
    )

    assert result == expected_result
    assert received["agent"] is tool_agent
    assert received["message"] == "Test request"


def test_router_sends_general_questions_to_answer_function(monkeypatch):
    expected_result = AssistantResponse(
        answer="An API enables software communication.",
        confidence=0.95,
        sources=[],
    )

    received = {}

    def fake_answer(client, question):
        received["client"] = client
        received["question"] = question
        return expected_result

    monkeypatch.setattr(
        router,
        "answer_question",
        fake_answer,
    )

    client = object()

    result = router.route_request(
        client,
        object(),
        "What is an API?",
    )

    assert result == expected_result
    assert received["client"] is client
    assert received["question"] == "What is an API?"


def test_router_rejects_empty_request():
    with pytest.raises(ValueError, match="Request cannot be empty"):
        router.route_request(
            object(),
            object(),
            "   ",
        )


def test_router_rejects_unknown_command():
    with pytest.raises(ValueError, match="Unknown command"):
        router.route_request(
            object(),
            object(),
            "/unknown Test request",
        )


def test_router_rejects_command_without_message():
    with pytest.raises(ValueError, match="Please provide a request"):
        router.route_request(
            object(),
            object(),
            "/calculate",
        )