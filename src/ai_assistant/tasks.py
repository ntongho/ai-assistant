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

                Use these categories:

                1. Delivery Delay
                2. Payment Issue
                3. Product Complaint
                4. General Enquiry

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