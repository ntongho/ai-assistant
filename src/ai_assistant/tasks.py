from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


def summarize_customer_message(client, message: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a customer support assistant
                for an LPG delivery company.

                Your task is to summarize customer complaints.

                Here are some examples:

                Customer message:
                I ordered 6kg of gas this morning,
                but it has not arrived.

                Summary:
                Customer ordered 6kg of gas this morning
                but has not received it.

                Customer message:
                I paid for my gas, but my payment
                has not been confirmed.

                Summary:
                Customer made a payment but has not
                received payment confirmation.

                Requirements:
                - Keep summaries short and clear.
                - Preserve important details.
                - Do not invent information.
                - Use simple English.
                """
            },
            {
                "role": "user",
                "content": f"Summarize this customer complaint:\n{message}"
            }
        ]
    )

    return response.choices[0].message.content

def classify_customer_message(client, message: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a customer support assistant
                for an LPG delivery company.

                Your task is to classify customer complaints.

                Use exactly one of these five categories:

                1. Delivery Delay:
                Customer has not received an order on time.

                2. Payment Issue:
                Problems involving payments, transactions,
                refunds or payment confirmation.

                3. Product Complaint:
                Problems involving gas quantity, gas quality,
                damaged cylinders or defective products.

                4. General Enquiry:
                Questions about prices, operating hours,
                delivery locations or company information.

                5. Service Complaint:
                Complaints about staff behaviour, rider
                reliability, customer service, professionalism
                or overall service quality.
                Examples:

                Customer message:
                I ordered 6kg of gas this morning,
                but it has not arrived.

                Category:
                Delivery Delay

                Customer message:
                I paid for my gas, but my payment
                has not been confirmed.

                Category:
                Payment Issue

                Customer message:
                I received less gas than I paid for.

                Category:
                Product Complaint

                Customer message:
                What are your operating hours?

                Category:
                General Enquiry

                Customer message:
                Your riders delay a lot

                Category:
                Service Complaint
                Requirements:
                - Choose only one category.
                - Choose the category that best matches
                  the customer's main issue.
                - Do not invent additional categories.
                - Return only the category name.
                - Do not include explanations.
                """
            },
            {
                "role": "user",
                "content": f"Classify this customer complaint:\n{message}"
            }
        ]
    )

    return response.choices[0].message.content




class CustomerComplaint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "Delivery Delay",
        "Payment Issue",
        "Product Complaint",
        "General Enquiry",
        "Service Complaint"
    ]
    confidence: float = Field(ge=0, le=1)
    reason: str
    urgent: bool

def classify_customer_message_structured(client, message: str) -> CustomerComplaint:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a customer support assistant
                for an LPG delivery company.

                Classify the customer's complaint using
                exactly one of these five categories:

                1. Delivery Delay:
                Customer has not received an order on time.

                2. Payment Issue:
                Problems involving payments, transactions,
                refunds or payment confirmation.

                3. Product Complaint:
                Problems involving gas quantity, gas quality,
                damaged cylinders or defective products.

                4. General Enquiry:
                Questions about prices, operating hours,
                delivery locations or company information.

                5. Service Complaint:
                Complaints about staff behaviour, rider
                reliability, customer service, professionalism
                or overall service quality.
                Choose the category that best represents
                the customer's main issue.

                Determine whether the complaint requires urgent attention.

                Set urgent to true ONLY when:
                - There is an immediate safety risk.
                - There is a serious disruption requiring immediate intervention.
                - The customer describes a time-critical situation.

                Set urgent to false for general dissatisfaction,
                service feedback, or complaints without immediate risk.

                Do not assume that every complaint is urgent.

                Provide a confidence score between 0 and 1.

                Explain your classification briefly.

                Do not invent information.
                """
            },
            {
                "role": "user",
                "content": f"Classify this customer complaint:\n{message}"
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "customer_complaint",
                "strict": True,
                "schema": CustomerComplaint.model_json_schema()
            }
        }
    )

    return CustomerComplaint.model_validate_json(
        response.choices[0].message.content
    )