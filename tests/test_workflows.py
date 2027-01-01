import pytest
from ai_assistant import workflows
from ai_assistant.tasks import CustomerComplaint


def test_complaint_workflow_chains_operations(monkeypatch):
    original_message = (
        "I paid for 12kg of gas yesterday, "
        "but the delivery has not arrived."
    )

    expected_summary = (
        "Customer paid for 12kg of gas yesterday "
        "but has not received the delivery."
    )

    expected_classification = CustomerComplaint(
        category="Delivery Delay",
        confidence=0.95,
        reason="The customer's delivery has not arrived.",
        urgent=False,
    )

    calls = {}
    execution_order = []

    def fake_summarizer(client, message):
        calls["summarizer"] = message
        execution_order.append("summarizer")
        return expected_summary

    def fake_classifier(client, message):
        calls["classifier"] = message
        execution_order.append("classifier")
        return expected_classification

    monkeypatch.setattr(
        workflows,
        "summarize_customer_message",
        fake_summarizer,
    )

    monkeypatch.setattr(
        workflows,
        "classify_customer_message_structured",
        fake_classifier,
    )

    result = workflows.run_complaint_workflow(
        client=None,
        message=original_message,
    )

    assert calls["summarizer"] == original_message
    assert calls["classifier"] == (
    f"Original customer complaint:\n{original_message}\n\n"
    f"Concise summary:\n{expected_summary}"
)

    assert result.summary == expected_summary
    assert result.classification == expected_classification
    assert execution_order == ["summarizer", "classifier"]

def test_complaint_workflow_stops_if_summarization_fails(monkeypatch):
    classifier_called = False

    def failing_summarizer(client, message):
        raise RuntimeError("Summarization failed.")

    def fake_classifier(client, message):
        nonlocal classifier_called
        classifier_called = True

    monkeypatch.setattr(
        workflows,
        "summarize_customer_message",
        failing_summarizer,
    )

    monkeypatch.setattr(
        workflows,
        "classify_customer_message_structured",
        fake_classifier,
    )

    with pytest.raises(RuntimeError, match="Summarization failed."):
        workflows.run_complaint_workflow(
            client=None,
            message="My delivery has not arrived.",
        )

    assert classifier_called is False
