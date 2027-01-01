from pydantic import BaseModel, ConfigDict

from .tasks import (
    CustomerComplaint,
    summarize_customer_message,
    classify_customer_message_structured,
)


class ComplaintWorkflowResult(BaseModel):
    """Store the outputs of the complaint processing workflow."""

    model_config = ConfigDict(extra="forbid")

    summary: str
    classification: CustomerComplaint


def run_complaint_workflow(
    client,
    message: str,
) -> ComplaintWorkflowResult:
    """Summarize and classify a customer complaint."""

    summary = summarize_customer_message(
        client,
        message,
    )

    classification_input = (
        f"Original customer complaint:\n{message}\n\n"
        f"Concise summary:\n{summary}"
    )

    classification = classify_customer_message_structured(
        client,
        classification_input,
    )

    return ComplaintWorkflowResult(
        summary=summary,
        classification=classification,
    )
