# AI Assistant

A command-line AI assistant built with Python and Groq. It supports general question answering, customer complaint summarization, complaint classification, structured AI responses, typed AI agents powered by PydanticAI, tool calling, prompt versioning, and context engineering.

## Project Goals

- Build a functional command-line AI assistant.
- Learn AI engineering fundamentals.
- Develop modular and maintainable Python applications.
- Implement structured outputs and reliable AI workflows.
- Explore LLM integration, prompt engineering, and response validation.
- Understand how typed AI agents work.
- Implement tool calling to enable AI agents to interact with Python functions.
- Implement context engineering and versioned prompt management.
- Develop automated tests for AI application components.

## Features

- **General Question Answering:** Answers general questions using an LLM.
- **Customer Complaint Summarization:** Produces concise summaries of customer complaints.
- **Customer Complaint Classification:** Categorizes complaints into predefined categories.
- **Structured Classification:** Returns validated JSON containing the complaint category, confidence, reason, and urgency.
- **Structured Answers:** Returns answers with confidence estimates and source references.
- **Response Validation:** Uses Pydantic to validate structured AI responses.
- **Typed AI Agents:** Uses PydanticAI to build agents with defined output types and validation rules.
- **Validation Retries:** Demonstrates how an agent can retry when its output fails custom validation.
- **Tool Calling:** Uses PydanticAI to allow agents to select and execute Python functions as tools.
- **Multiple Tool Integration:** Supports calculator and company knowledge search tools for handling different user requests.
- **Prompt Versioning:** Stores agent instructions in external, version-controlled prompt files.
- **Context Engineering:** Dynamically assembles user messages, relevant additional information, and conversation history.
- **Automated Testing:** Uses pytest to verify prompt loading and context construction.

## Technology Stack

- Python 3.12
- Groq API
- OpenAI Python SDK
- Pydantic
- PydanticAI
- python-dotenv
- uv
- pytest
- Git and GitHub

## Project Structure

```text
ai-assistant/
│
├── prompts/
│   └── tool_agent_v1.txt
│
├── src/
│   └── ai_assistant/
│       ├── __init__.py
│       ├── agents.py
│       ├── context.py
│       ├── tasks.py
│       └── tools.py
│
├── tests/
│   └── test_context.py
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

This installs the project dependencies and development dependencies declared in the project configuration.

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

The calculator and company knowledge search tools are currently available through the PydanticAI agent implementation and are not separate CLI commands.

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

### Example 5: Calculator Tool

**Input:**

```text
What is 25 multiplied by 1250?
```

**Tool Execution:**

```text
Tool: calculate
Arguments: {"a": 25, "b": 1250, "operation": "multiply"}
Result: 31250.0
```

**Output:**

```text
The result is 31,250.
```

The calculator tool performs arithmetic operations using a Python function registered with PydanticAI.

Supported operations:

- Addition
- Subtraction
- Multiplication
- Division

The operation argument uses Python's `Literal` type to restrict it to supported choices. The function also handles division-by-zero errors.

### Example 6: Company Knowledge Search Tool

**Input:**

```text
What are the customer support operating hours?
```

**Tool Execution:**

```text
Tool: search_company_knowledge
```

**Output:**

```text
OneGas customer support operates from 8:00 AM to 6:00 PM, Monday to Saturday.
```

The search tool retrieves information from a local Python dictionary containing demonstration company information.

**Note:** The company knowledge entries are fictional demonstration data created for this learning project. They are not verified OneGas policies.

### Example 7: Multiple Tool Calling

**Input:**

```text
I purchased 25 kg of gas at 1250 naira per kg. How much did I spend, and what are the customer support operating hours?
```

**Tool Execution:**

The agent selected and executed two tools:

1. `search_company_knowledge` to retrieve the demonstration operating-hours information.
2. `calculate` to multiply 25 by 1250.

**Output:**

```text
You spent ₦31,250 on the gas.

Customer support operates from 8:00 AM to 6:00 PM, Monday to Saturday.
```

This demonstrates how an AI agent can use multiple tools to handle a single request by retrieving information and performing calculations before generating its final response.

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

## Tool Calling

The application demonstrates how an AI agent can use Python functions to perform tasks.

Two tools are currently registered with the PydanticAI agent.

### Calculator Tool

The `calculate()` function supports basic arithmetic operations.

It accepts:

- `operation`: The mathematical operation to perform.
- `a`: The first numerical value.
- `b`: The second numerical value.

The `Literal` type restricts the operation to `add`, `subtract`, `multiply`, or `divide`.

### Company Knowledge Search Tool

The `search_company_knowledge()` function retrieves information from the local `COMPANY_KNOWLEDGE` dictionary.

The current implementation uses basic keyword matching to identify potentially relevant entries.

It is a simple retrieval demonstration, not semantic search, live internet search, or a production RAG system.

### How Tool Calling Works

1. The user submits a request.
2. The model determines whether a tool is needed.
3. The model generates a structured tool-call request with arguments.
4. PydanticAI executes the corresponding Python function.
5. The function returns its result.
6. The result is passed back to the model.
7. The model generates a final response using the available information.

Tool execution was verified by inspecting PydanticAI's message history, including `ToolCallPart` and `ToolReturnPart`.

## Context Engineering

The application separates static agent instructions from dynamic request context.

Context engineering involves selecting, organizing, and managing the information supplied to an LLM to help it produce relevant and useful responses.

### Prompt Versioning

Agent instructions are stored in external files inside the `prompts/` directory.

The current tool agent uses:

```text
prompts/tool_agent_v1.txt
```

Instead of hardcoding the agent's instructions inside `agents.py`, the application loads them from this external file.

This approach makes prompts easier to:

- Edit without changing application logic.
- Version and compare.
- Reuse across different components.
- Test independently.
- Maintain as application requirements evolve.

### Context Builder

The `context.py` module provides two functions:

**1. `load_prompt()`**

Loads versioned prompt instructions from the prompts directory.

**2. `build_context()`**

Assembles the information supplied to the agent.

The context builder supports three components:

| Component | Responsibility |
|---|---|
| `conversation_history` | Provides relevant information about previous interactions. |
| `additional_context` | Supplies other relevant supporting information. |
| `user_message` | Contains the user's current request. |

Optional context components are included only when provided.

This prevents unnecessary information from being added to unrelated requests.

### Agent Integration

The `create_tool_agent()` function loads its instructions from the external prompt file.

The `run_tool_agent()` function builds the dynamic context before passing it to the agent.

This separates information preparation from agent execution.

### Testing

Automated tests are located in:

```text
tests/test_context.py
```

They verify:

- Successful prompt loading.
- Context construction with all components.
- Context construction without optional information.

## Automated Testing

The project uses pytest for automated testing.

### Run Tests

```bash
uv run pytest -v
```

### Run Tests with Python Compilation

```bash
uv run python -m compileall src/ai_assistant tests
```

### Verify Git Changes

```bash
git diff --check
```

The Day 10 context-engineering tests currently cover three scenarios:

1. Loading an external versioned prompt.
2. Building context with conversation history and additional information.
3. Building context without optional information.

## Current Limitations

- The assistant does not yet retrieve information from external documents or a production company knowledge base.
- General answers rely on the language model's existing knowledge.
- Confidence scores are model-generated estimates, not calibrated probabilities.
- Source references are not automatically retrieved or independently verified.
- The agent's urgency validation uses a simple keyword-based heuristic and is not a dependable safety mechanism.
- The company knowledge search tool currently uses basic keyword matching rather than semantic search.
- Keyword matching may retrieve irrelevant information when common words appear across multiple knowledge entries.
- The company knowledge dictionary contains fictional demonstration data rather than verified company information.
- Tool outputs are not automatically guaranteed to be accurate or trustworthy and may require additional validation.
- The context builder currently accepts context supplied by the application; it does not independently retrieve documents or automatically manage persistent conversation memory.
- AI-generated classifications and responses may require human review.

## Learning Journey

This project is part of my AI Engineering learning journey, where I am progressively building practical AI applications while learning Python, LLM integration, prompt engineering, structured outputs, validation, AI agents, tool calling, context engineering, backend development, and deployment.

The project is developed incrementally, with implementation, testing, documentation, and GitHub version control forming part of the learning process.

## Author

Benjamin Ntongho

GitHub: [@ntongho](https://github.com/ntongho)