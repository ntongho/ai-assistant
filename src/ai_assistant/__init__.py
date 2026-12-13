import os

from dotenv import load_dotenv
from openai import OpenAI
from .tasks import summarize_customer_message, classify_customer_message


load_dotenv()


def main() -> None:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY was not found in the environment.")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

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


        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": question}
            ]
        )

        answer = response.choices[0].message.content

        print(f"\nAI Assistant: {answer}\n")


if __name__ == "__main__":
    main()