from typing import Literal


def calculate(
    operation: Literal["add", "subtract", "multiply", "divide"],
    a: float,
    b: float,
) -> float:
    """Perform a basic mathematical calculation."""

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero.")

        return a / b

    else:
        raise ValueError(f"Unsupported operation: {operation}")


# Fictional demonstration data, not verified OneGas policies.
COMPANY_KNOWLEDGE = {
    "operating_hours": (
        "OneGas customer support operates from "
        "8:00 AM to 6:00 PM, Monday to Saturday."
    ),
    "delivery_policy": (
        "OneGas delivers LPG to customers' homes. "
        "Customers should provide their delivery address "
        "and confirm their order before delivery."
    ),
    "payment_policy": (
        "Customers should confirm the applicable price "
        "before making payment."
    ),
}


def search_company_knowledge(query: str) -> str:
    """Search company knowledge using individual keywords."""

    query_words = set(query.lower().split())

    if not query_words:
        return "Please provide a search query."

    results = []

    for key, value in COMPANY_KNOWLEDGE.items():
        searchable_text = f"{key} {value}".lower()

        if any(word in searchable_text for word in query_words):
            results.append(f"{key}: {value}")

    if results:
        return "\n".join(results)

    return "No relevant information found."