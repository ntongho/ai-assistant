# Day 2 — uv, Dependencies and APIs



## Learning objectives

- Understand Python dependencies and package management with uv.
- Understand the difference between APIs and SDKs.
- Understand how Python applications communicate with AI model providers.
- Connect a Python application to Groq using the OpenAI SDK.
- Protect API keys using environment variables.
- Build a continuous-interaction terminal AI assistant.

## Concepts learned

### 1. Dependencies

Dependencies are external libraries or packages that an application relies on to perform specific tasks.

Packages installed:

- `openai` — communicates with OpenAI-compatible APIs.
- `pydantic` — provides data validation and structured data handling.
- `python-dotenv` — loads environment variables from `.env`.

Used `uv add` to install dependencies and update `pyproject.toml` and `uv.lock`.

### 2. API vs SDK

An API defines how different software applications communicate.

An SDK provides programming tools that make interacting with an API easier.

### 3. Groq API integration

Connected the Python application to Groq using the OpenAI Python SDK.

Configured the client with:

- Groq API base URL: `https://api.groq.com/openai/v1`
- Model: `openai/gpt-oss-20b`
- API key loaded from an environment variable.

### 4. Environment variables and security

Used `python-dotenv` and Python's `os` module.

- `load_dotenv()` loads variables from `.env`.
- `os.getenv()` retrieves a specific environment variable.

Updated `.gitignore` to prevent `.env` and other secret environment files from being committed while allowing `.env.example`.

### 5. Continuous interaction

Implemented a `while True` loop to allow multiple questions.

Practised:

- `break` to terminate a loop.
- `continue` to skip the current iteration.
- `.strip()` to remove surrounding whitespace.
- `.lower()` to make the exit command case-insensitive.

### 6. Conversation memory

Learned that our current implementation sends only the latest question with each API request. It therefore does not maintain conversational context.

To support conversation history, the application must retain and resend previous messages or use an API feature that manages conversation state.

## Practical achievement

Built a terminal-based AI assistant that:

1. Loads its Groq API key securely.
2. Initializes an API client.
3. Accepts questions from the user.
4. Sends questions to a Groq-hosted AI model.
5. Extracts and displays generated responses.
6. Supports multiple questions in one session.
7. Terminates when the user types `exit`.

## Knowledge assessment

- Conceptual understanding: 100%.
- Practical implementation: Verified.
- Independent problem-solving: Successfully explained the continuous-loop logic.
- Ability to explain concepts: Demonstrated.

## Challenges and observations

- Learned why API keys should never be hardcoded or committed to GitHub.
- Observed that AI responses can sometimes be vague or incomplete.
- Recognized the importance of validating and evaluating AI-generated outputs.

