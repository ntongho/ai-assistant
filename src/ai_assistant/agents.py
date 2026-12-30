from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator
from pydantic_ai import Agent, ModelRetry

from .context import build_context, load_prompt
from .tools import calculate, search_company_knowledge

class AgentCustomerComplaint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "Delivery Delay",
        "Payment Issue",
        "Product Complaint",
        "General Enquiry",
        "Service Complaint",
    ]

    confidence: float = Field(ge=0, le=1)
    reason: str
    urgent: bool

    @model_validator(mode="after")
    def validate_urgency_reason(self) -> Self:
        if self.urgent and not self.reason.strip():
            raise ValueError(
                "An urgent complaint must include a reason."
            )

        return self

def create_customer_complaint_agent() -> Agent:
    agent = Agent(
        "groq:openai/gpt-oss-20b",
        output_type=AgentCustomerComplaint,
        instructions="""
        You are a customer support AI agent
        for an LPG delivery company.

        Classify customer complaints using exactly
        one of the five available categories.

        Determine whether the complaint requires urgent attention.

        Set urgent to true ONLY when:
        - There is an immediate safety risk.
        - There is a serious disruption requiring immediate intervention.
        - The situation is time-critical.

        Do not assume every complaint is urgent.

        Explain your classification briefly.
        Do not invent information.
        """
    )

    @agent.output_validator
    def validate_agent_output(
        ctx,
        output: AgentCustomerComplaint
    ) -> AgentCustomerComplaint:

        if output.urgent:
            reason = output.reason.lower()

            indicators = [
                "safety",
                "leak",
                "fire",
                "risk",
                "immediate",
                "time-critical",
            ]

            if not any(word in reason for word in indicators):
                raise ModelRetry(
                    "You marked this complaint as urgent, "
                    "but the reason does not explain an "
                    "immediate safety risk or time-critical situation. "
                    "Review your classification and try again."
                )

        return output

    return agent

def run_customer_complaint_agent(
    agent: Agent,
    message: str
) -> AgentCustomerComplaint:

    result = agent.run_sync(
        f"Classify this customer complaint:\n{message}"
    )

    return result.output


def create_tool_agent() -> Agent:
    instructions = load_prompt("tool_agent_v1.txt")

    agent = Agent(
        "groq:openai/gpt-oss-20b",
        instructions=instructions,
    )

    agent.tool_plain(calculate)
    agent.tool_plain(search_company_knowledge)

    return agent

def run_tool_agent(
    agent: Agent,
    user_message: str,
    additional_context: str | None = None,
    conversation_history: str | None = None,
) -> str:

    context = build_context(
        user_message=user_message,
        additional_context=additional_context,
        conversation_history=conversation_history,
    )

    result = agent.run_sync(context)

    return result.output
