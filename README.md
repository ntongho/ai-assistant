# AI Assistant

A command-line AI assistant built with Python and Groq. It supports general question answering, customer complaint summarization, complaint classification, structured AI responses, and typed AI agents powered by PydanticAI.

## Project Goals

- Build a functional command-line AI assistant.
- Learn AI engineering fundamentals.
- Develop modular and maintainable Python applications.
- Implement structured outputs and reliable AI workflows.
- Explore LLM integration, prompt engineering, and response validation.
- Understand how typed AI agents work.

## Features

- **General Question Answering:** Answers general questions using an LLM.
- **Customer Complaint Summarization:** Produces concise summaries of customer complaints.
- **Customer Complaint Classification:** Categorizes complaints into predefined categories.
- **Structured Classification:** Returns validated JSON containing the complaint category, confidence, reason, and urgency.
- **Structured Answers:** Returns answers with confidence estimates and source references.
- **Response Validation:** Uses Pydantic to validate structured AI responses.
- **Typed AI Agents:** Uses PydanticAI to build agents with defined output types and validation rules.
- **Validation Retries:** Demonstrates how an agent can retry when its output fails custom validation.

## Technology Stack

- Python 3.12
- Groq API
- OpenAI Python SDK
- Pydantic
- PydanticAI
- python-dotenv
- uv
- Git and GitHub

## Project Structure

```text
ai-assistant/
│
├── src/
│   └── ai_assistant/
│       ├── __init__.py
│       ├── agents.py
│       └── tasks.py
│
├── .env.example
├── .gitignore
├── .python-version
├── README.md
├── journal.md
├── pyproject.toml
└── uv.lock
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ntongho/ai-assistant.git
cd ai-assistant
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

Then run:

```bash
uv sync
```

### 3. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Open `.env` and add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never commit your `.env` file or expose your API key publicly.

### 4. Run the application

```bash
uv run ai-assistant
```

## Available Commands

| Command | Description |
|---|---|
| `/summarize` | Summarizes a customer complaint. |
| `/classify` | Classifies a customer complaint into a predefined category. |
| `/classify-structured` | Classifies a complaint and returns validated structured JSON. |
| `/agent-classify` | Uses a PydanticAI agent to classify a complaint with typed output and custom validation. |
| Normal text input | Answers general questions using the AI model. |
| `exit` | Exits the application. |

## Complaint Categories

The complaint classifier supports five categories:

1. **Delivery Delay:** Late or undelivered orders.
2. **Payment Issue:** Payment transactions, refunds, or payment confirmation problems.
3. **Product Complaint:** Issues involving gas quantity, quality, damaged cylinders, or defective products.
4. **General Enquiry:** Questions about prices, operating hours, delivery locations, and company information.
5. **Service Complaint:** Complaints about staff behaviour, rider reliability, professionalism, and customer service.

## Example Runs

The following examples demonstrate the application's main capabilities using actual test runs.

### Example 1: General Question Answering

**Input:**

```text
You: What is the difference between an API and an SDK?
```

**Output:**

```text
AI Assistant: An API (Application Programming Interface) is a set of rules and specifications that software programs can follow to communicate with each other. It defines the endpoints, methods, and data formats for accessing the functionality of a service. An SDK (Software Development Kit) is a collection of tools, libraries, documentation, and sometimes sample code that helps developers build applications using a particular platform or API. In short, an API is the interface you call, while an SDK provides the tools and code to make using that API easier.

Confidence: 90%
Sources: No external sources provided.
```

### Example 2: Customer Complaint Summarization

**Command:**

```text
You: /summarize
```

**Input:**

```text
Customer complaint: I ordered gas yesterday morning and it has still not been delivered. I have called customer care twice, but nobody has given me a clear update. This is very frustrating.
```

**Output:**

```text
Customer Summary: Customer ordered gas yesterday morning but it has not been delivered. They called customer care twice, received no clear update, and are frustrated.
```

### Example 3: Structured Complaint Classification

**Command:**

```text
You: /classify-structured
```

**Input:**

```text
Customer complaint: I am tired of your service. Your riders are so unreliable. I have had to wait several times for my gas delivery, and nobody takes responsibility.
```

**Output:**

```json
{
    "category": "Service Complaint",
    "confidence": 0.9,
    "reason": "The customer complains about unreliable riders and lack of responsibility, indicating a problem with the quality of service rather than delivery timing, payment, product, or general inquiries.",
    "urgent": false
}
```

### Example 4: PydanticAI Agent Classification

**Command:**

```text
You: /agent-classify
```

**Input:**

```text
Customer complaint: My gas cylinder is leaking inside my kitchen. I am worried it could cause a fire.
```

**Output:**

```json
{
    "category": "Product Complaint",
    "confidence": 0.99,
    "reason": "The customer reports a leaking gas cylinder, indicating a defect or malfunction of the product, which falls under a product complaint. The potential fire hazard makes it a safety-critical situation, thus urgent.",
    "urgent": true
}
```

This example demonstrates a PydanticAI agent returning structured output through the `AgentCustomerComplaint` Pydantic model.

The agent uses:

- `output_type` to define its expected output structure.
- Pydantic model validation to enforce data constraints.
- A PydanticAI output validator to apply additional validation rules.
- `ModelRetry` to request another response when custom output validation fails.

The retry mechanism was also tested separately using a controlled validation failure. The first response was rejected, and the agent generated a second response that passed validation.

**Note:** The keyword-based urgency validation is a learning demonstration, not a reliable safety detector. AI classifications should not replace human judgement or emergency response procedures.

## Structured Responses

The application uses Pydantic models to validate structured responses.

### General Assistant Response

```json
{
    "answer": "Python is a high-level programming language.",
    "confidence": 0.95,
    "sources": []
}
```

The response contains:

- `answer`: The AI-generated answer.
- `confidence`: The model's self-reported confidence estimate, between 0 and 1.
- `sources`: A list of supporting references explicitly supplied to the assistant.

The application instructs the model not to invent sources. When no sources are supplied or retrieved, the list should be empty.

### Structured Complaint Classification

```json
{
    "category": "Service Complaint",
    "confidence": 0.95,
    "reason": "The customer is dissatisfied with the reliability of the service.",
    "urgent": false
}
```

Pydantic validates the response against the expected data structure and field constraints.

### PydanticAI Agent Output

The PydanticAI agent uses the `AgentCustomerComplaint` model to define and validate its output.

Additional validation can be implemented through:

- Pydantic model validators for rules involving model fields.
- PydanticAI output validators for agent-level checks.
- `ModelRetry` to request a corrected response when an output validator rejects the result.

## Current Limitations

- The assistant does not yet retrieve information from external documents or a company knowledge base.
- General answers rely on the language model's existing knowledge.
- Confidence scores are model-generated estimates, not calibrated probabilities.
- Source references are not automatically retrieved or independently verified.
- The agent's urgency validation uses a simple keyword-based heuristic and is not a dependable safety mechanism.
- AI-generated classifications and responses may require human review.

## Learning Journey

This project is part of my AI Engineering learning journey, where I am progressively building practical AI applications while learning Python, LLM integration, prompt engineering, structured outputs, validation, AI agents, backend development, and deployment.

## Author

Benjamin Ntongho

GitHub: [@ntongho](https://github.com/ntongho)