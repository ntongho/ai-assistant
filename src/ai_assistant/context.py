from pathlib import Path


PROMPTS_DIR = Path(__file__).resolve().parents[2] / "prompts"


def load_prompt(prompt_name: str) -> str:
    """Load a versioned prompt from the prompts directory."""
    prompt_path = PROMPTS_DIR / prompt_name

    return prompt_path.read_text(encoding="utf-8").strip()


def build_context(
    user_message: str,
    additional_context: str | None = None,
    conversation_history: str | None = None,
) -> str:
    """Build the dynamic context for an AI request."""

    context_parts = []

    if conversation_history:
        context_parts.append(
            f"Relevant conversation history:\n{conversation_history}"
        )

    if additional_context:
        context_parts.append(
            f"Relevant additional information:\n{additional_context}"
        )

    context_parts.append(
        f"Current user message:\n{user_message}"
    )

    return "\n\n".join(context_parts)