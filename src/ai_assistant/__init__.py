import os

from dotenv import load_dotenv
from openai import APIError, OpenAI
from pydantic import ValidationError

from .tasks import (
    AssistantResponse,
    answer_question,
    classify_customer_message,
    classify_customer_message_structured,
    summarize_customer_message,
)

from .agents import (
    create_customer_complaint_agent,
    create_tool_agent,
    run_customer_complaint_agent,
)
from .router import route_request
from .workflows import ComplaintWorkflowResult

load_dotenv()

def main() -> None:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY was not found in the environment.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )
    tool_agent = create_tool_agent()

    print("Welcome to your AI Assistant!")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.\n")
            continue

        if question.lower() == "/summarize":
            message = input("Customer complaint: ").strip()

            if not message:
                print("Please enter a customer complaint.\n")
                continue

            summary = summarize_customer_message(client, message)

            print(f"\nCustomer Summary: {summary}\n")
            continue

        if question.lower() == "/classify":
            message = input("Customer complaint: ").strip()

            if not message:
                print("Please enter a customer complaint.\n")
                continue

            category = classify_customer_message(client, message)

            print(f"\nCustomer Category: {category}\n")
            continue

        if question.lower() == "/classify-structured":
            message = input("Customer complaint: ").strip()

            if not message:
                print("Please enter a customer complaint.\n")
                continue

            try:
                result = classify_customer_message_structured(client, message)

                print("\nStructured Classification:")
                print(result.model_dump_json(indent=4))
                print()

            except APIError as error:
                print(f"API error: {error}\n")

            except ValidationError as error:
                print(f"Response validation failed: {error}\n")

            except ValueError as error:
                print(f"Invalid response: {error}\n")

            continue

        if question.lower() == "/agent-classify":
            message = input("Customer complaint: ").strip()

            if not message:
                print("Please enter a customer complaint.\n")
                continue

            try:
                agent = create_customer_complaint_agent()

                result = run_customer_complaint_agent(
                    agent,
                    message
                )

                print("\nPydanticAI Classification:")
                print(result.model_dump_json(indent=4))
                print()

            except Exception as error:
                print(f"Agent execution failed: {error}\n")

            continue

        try:
            result = route_request(
                client=client,
                tool_agent=tool_agent,
                request=question,
            )

            if isinstance(result, ComplaintWorkflowResult):
                print("\nComplaint Workflow Result:")
                print(f"Summary: {result.summary}")
                print("\nClassification:")
                print(result.classification.model_dump_json(indent=4))

            elif isinstance(result, AssistantResponse):
                print(f"\nAI Assistant: {result.answer}")
                print(f"Confidence: {result.confidence:.0%}")

                if result.sources:
                    print("Sources:")
                    for source in result.sources:
                        print(f"- {source}")
                else:
                    print("Sources: No external sources provided.")

            else:
                print(f"\nAI Assistant: {result}")

            print()

        except (APIError, ValidationError, ValueError) as error:
            print(f"Request failed: {error}\n")

if __name__ == "__main__":
    main()
