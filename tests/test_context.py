from ai_assistant.context import build_context, load_prompt


def test_load_prompt():
    prompt = load_prompt("tool_agent_v1.txt")

    assert "helpful assistant" in prompt
    assert "calculate tool" in prompt


def test_build_context_with_all_components():
    context = build_context(
        user_message="Can I get a delivery tomorrow?",
        additional_context="Customers must confirm their orders.",
        conversation_history="The customer asked about LPG delivery.",
    )

    assert "Current user message:" in context
    assert "Can I get a delivery tomorrow?" in context
    assert "Relevant additional information:" in context
    assert "Customers must confirm their orders." in context
    assert "Relevant conversation history:" in context
    assert "The customer asked about LPG delivery." in context


def test_build_context_without_optional_information():
    context = build_context("What is Python?")

    assert "What is Python?" in context
    assert "Relevant additional information:" not in context
    assert "Relevant conversation history:" not in context