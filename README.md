# AI Assistant

A command-line AI assistant built with Python and Groq. It supports general question answering, customer complaint summarization, complaint classification, and structured AI responses validated with Pydantic.

## Project Goals

- Build a functional command-line AI assistant.
- Learn AI engineering fundamentals.
- Develop modular and maintainable Python applications.
- Implement structured outputs and reliable AI workflows.
- Explore LLM integration, prompt engineering, and response validation.

## Features

- **General Question Answering:** Answers general questions using an LLM.
- **Customer Complaint Summarization:** Produces concise summaries of customer complaints.
- **Customer Complaint Classification:** Categorizes complaints into predefined categories.
- **Structured Classification:** Returns validated JSON containing the complaint category, confidence, reason, and urgency.
- **Structured Answers:** Returns answers with confidence estimates and source references.
- **Response Validation:** Uses Pydantic to validate structured AI responses.

## Technology Stack

- Python 3.12
- Groq API
- OpenAI Python SDK
- Pydantic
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

Once the application starts, you can interact with it using the following commands.

| Command | Description |
|---|---|
| `/summarize` | Summarizes a customer complaint. |
| `/classify` | Classifies a customer complaint into a predefined category. |
| `/classify-structured` | Classifies a complaint and returns validated structured JSON. |
| Normal text input | Answers general questions using the AI model. |
| `exit` | Exits the application. |

## Complaint Categories

The complaint classifier supports five categories:

1. **Delivery Delay:** Late or undelivered orders.
2. **Payment Issue:** Payment transactions, refunds, or payment confirmation problems.
3. **Product Complaint:** Issues involving gas quantity, quality, damaged cylinders, or defective products.
4. **General Enquiry:** Questions about prices, operating hours, delivery locations, and company information.
5. **Service Complaint:** Complaints about staff behaviour, rider reliability, professionalism, and customer service.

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

## Current Limitations

- The assistant does not yet retrieve information from external documents or a company knowledge base.
- General answers rely on the language model's existing knowledge.
- Confidence scores are model-generated estimates, not calibrated probabilities.
- Source references are not automatically retrieved or independently verified.
- AI-generated classifications and responses may require human review.

## Learning Journey

This project is part of my AI Engineering learning journey, where I am progressively building practical AI applications while learning Python, LLM integration, prompt engineering, structured outputs, validation, backend development, and deployment.

## Author

Benjamin Ntongho

GitHub: [@ntongho](https://github.com/ntongho)
