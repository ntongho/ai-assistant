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



# Day 3 — Prompt Engineering I

AI Engineering Foundations
Prompt Engineering I

## 1. Learning Objectives

The objectives for today were to:

- Understand prompt engineering and its importance in AI applications.
- Learn the major components of an effective prompt.
- Understand how roles, tasks, context, and constraints influence AI responses.
- Learn how XML tags can organize prompt instructions.
- Experiment with different prompt structures and compare their outputs.

## 2. Concepts Learned

### What is a prompt?

A prompt is an instruction or information given to an AI model to guide its response.

### What is prompt engineering?

Prompt engineering involves designing, structuring, testing, and improving instructions given to an AI model to obtain useful, relevant, and reliable responses.

### Components of an effective prompt

1. **Role:** Defines the role or identity the AI should adopt.
2. **Task:** Explains what the AI is expected to do.
3. **Context:** Provides background information that helps the AI understand the situation.
4. **Constraints:** Establishes rules and boundaries the AI must follow.
5. **Output format:** Specifies how the response should be organized or presented.

### Understanding XML tags

XML-style tags are labels used to organize different sections of a prompt.

Examples include:

- `<role>`
- `<task>`
- `<context>`
- `<requirements>`
- `<output_format>`

They help separate instructions and context, making complex prompts easier to structure.

XML tags do not guarantee correct responses, but they can make instructions clearer and more organized.

## 3. Practical Implementation

### Independent exercise: Customer complaint response

I created an XML-structured prompt for a customer support assistant working for a gas delivery company.

The scenario involved a customer who had placed an order but had not received her gas since the previous day.

My prompt included:

- A customer support role.
- A task to apologize for the inconvenience.
- Context explaining the customer's situation.
- Requirements for simple English, politeness, and avoiding unnecessary jargon.
- An output format specifying the structure of the response.

### Improvement identified

I learned that prompts should prevent AI models from making unsupported claims.

For example, an AI assistant should not promise that a delivery is being handled or provide a delivery time unless that information has been confirmed.

## 4. Prompt Comparison Experiment

I tested three different prompts using my CLI AI assistant.

**Experiment 1 — Basic prompt**

Prompt: `Explain customer retention.`

Observation: The response contained a lot of information and was less focused.

**Experiment 2 — Role-based prompt**

Prompt: `You are a business consultant. Explain customer retention to a small business owner using three examples.`

Observation: The response was more concise.

**Experiment 3 — XML-structured prompt**

I used role, context, task, requirements, and output format tags.

Observation: This produced the best response of the three. It followed the instructions more closely and provided a more organized answer.

### Key takeaway

Providing clearer instructions, relevant context, and specific output requirements can improve the usefulness and consistency of AI responses.


## 5. Knowledge Assessment

**Score: 58/70 (82.9%)**

I demonstrated an understanding of:

- The meaning and importance of prompt engineering.
- The difference between a role and a task.
- The purpose of context in a prompt.
- How constraints guide AI responses.
- How XML tags organize prompt instructions.
- Why XML tags do not guarantee correctness.
- Why different prompts should be tested and compared.

### Areas for improvement

I need to understand context more deeply and recognize that constraints can control more than response length. They can also establish boundaries around tone, accuracy, content, and unsupported claims.

I also learned that prompt comparisons should be based on clear evaluation criteria, such as relevance, accuracy, instruction-following, and output format.

## 6. Practical Lessons

- A vague prompt can produce broad or unfocused responses.
- Adding a role can give the AI clearer direction.
- Context helps the AI understand the situation.
- Constraints help prevent unwanted or unsupported responses.
- Output formats make responses easier to use.
- Testing different prompts helps identify which instructions work best.

## 7. Day 3 Summary

Today, I learned how to design and improve prompts using roles, tasks, context, constraints, output formats, and XML-style tags.

I also applied these concepts to a real-world customer support scenario and compared three prompt structures using my CLI AI assistant.

The most important lesson was that effective AI engineering requires more than simply sending questions to an AI model. It requires giving clear instructions, testing responses, and improving prompts based on the results.

# Day 4 - Prompt Engineering II

## Learning Objectives
- Understand zero-shot, one-shot and few-shot prompting.
- Understand how examples guide AI responses.
- Build a customer complaint summarizer.
- Build a customer complaint classifier.
- Test AI responses using different customer scenarios.

## Concepts Learned

### Zero-shot Prompting
Giving an AI a task without providing examples of the expected input-output pattern.

### Few-shot Prompting
Providing an AI with examples that demonstrate the expected input-output pattern.

Few-shot prompting helps guide the model's responses and improve consistency.

### Summarization
The process of reducing a longer customer message into a shorter version while preserving important information.

### Classification
The process of assigning an input to a predefined category.

## Practical Implementation

Implemented two AI-powered functions in `src/ai_assistant/tasks.py`:

1. `summarize_customer_message()`
   - Summarizes customer complaints.
   - Uses few-shot examples.
   - Preserves important details.
   - Avoids inventing information.

2. `classify_customer_message()`
   - Classifies customer complaints.
   - Uses four predefined categories:
     - Delivery Delay
     - Payment Issue
     - Product Complaint
     - General Enquiry
   - Uses few-shot examples to guide classification.

## CLI Integration

Integrated two commands into the AI assistant:

- `/summarize`
- `/classify`

The assistant can still answer general questions.

## Testing

Tested the summarizer using customer delivery complaints.

Tested the classifier using seven scenarios, including:
- Delivery delays.
- Payment issues.
- Product complaints.
- General enquiries.
- Ambiguous complaints.
- Damaged cylinders.
- Product pricing enquiries.

All seven classification test cases returned the expected categories.

Note: These results demonstrate successful testing against the selected examples, not guaranteed real-world accuracy.

## Important Lessons
- Examples help guide AI output.
- Few-shot prompting is not model training or fine-tuning.
- AI outputs should be tested against different scenarios.
- Ambiguous inputs can expose weaknesses in AI systems.
- Our current classifier supports only one category per complaint.
- Multi-label classification could address complaints involving multiple issues.

## Knowledge Assessment
Score: 46/50 (92%)

## Project Progress
Completed the summarizer and classifier components of the CLI AI assistant.

## Next Steps
Proceed to structured outputs, validation and Pydantic models.

# Day 5: Structured Outputs, Validation and Pydantic

## Learning Objectives

Understand structured AI outputs, JSON, Pydantic validation, and how to integrate structured responses into an AI application.

## Concepts Learned

1. **Structured Outputs:** Ensuring an AI model returns information in a predefined format that an application can process.
2. **JSON:** JavaScript Object Notation, a standard format for representing and exchanging structured data.
3. **Pydantic:** A Python library for defining data models and validating data.
4. **BaseModel:** The foundation for creating Pydantic models.
5. **Literal:** Restricts a field to a predefined set of permitted values.
6. **Field:** Adds constraints and metadata to model fields.
7. **ConfigDict:** Configures model behaviour, including rejecting unexpected fields using `extra="forbid"`.
8. **model_dump():** Converts a Pydantic model into a Python dictionary.
9. **model_dump_json():** Converts a Pydantic model into a JSON string.
10. **model_validate_json():** Parses JSON and validates it against a Pydantic model.

## Practical Implementation

Created a `CustomerComplaint` Pydantic model with:

- category
- confidence
- reason
- urgent

Implemented five complaint categories:

- Delivery Delay
- Payment Issue
- Product Complaint
- General Enquiry
- Service Complaint

Added confidence constraints between 0 and 1 and strict JSON Schema configuration.

Integrated Groq structured outputs into the CLI using the OpenAI Python SDK.

Added `/classify-structured` to return validated JSON responses.

Updated the ordinary `/classify` command to support all five categories.

Improved urgency instructions to distinguish ordinary dissatisfaction from situations requiring immediate attention.

## Testing

Successfully tested:

- Valid and invalid Pydantic data.
- Invalid category values.
- Confidence values outside the permitted range.
- Structured classification through Groq.
- Customer service complaints.
- Product complaints involving inaccurate refills.
- Urgent safety-related complaints involving a leaking gas cylinder.
- Summarization and ordinary classification.
- Empty CLI input and application exit.

Verified Python compilation and Git whitespace checks.

## Key Lessons

- Valid JSON does not automatically mean correct information.
- Pydantic validates structure and data types, not the factual correctness of an AI response.
- Strict JSON Schema helps enforce predictable output structures.
- Clear instructions and business rules improve classification consistency.
- Confidence scores generated by an LLM should not automatically be treated as calibrated probabilities.
- Safety-related classifications should trigger appropriate response workflows in production systems.

## Challenges Encountered

Groq initially rejected the JSON Schema because the model did not explicitly forbid additional properties.

Resolved this by configuring the Pydantic model with:

`ConfigDict(extra="forbid")`

Also learned to use an explicit `.env` path when testing environment variables through a Python heredoc.

## Final Project Progress

The CLI assistant now supports:

- General AI conversation.
- Customer complaint summarization.
- Ordinary complaint classification.
- Structured complaint classification with Pydantic validation.

# Day 6: Polish CLI — Structured Answers, Confidence and Sources

## Learning Objectives

Improve the CLI AI assistant by implementing structured question answering, confidence estimates, source references and clear documentation.

## Concepts Learned

1. **Structured AI Responses:** Returning AI-generated information in predefined fields rather than unstructured text.
2. **Confidence Estimates:** A model-generated estimate indicating how confident it is in an answer. These estimates are not necessarily calibrated probabilities.
3. **Source Integrity:** An AI assistant should not invent references or claim to have accessed documents it has not accessed.
4. **Empty Source Lists:** When no supporting sources are supplied or retrieved, the application should return an empty list.
5. **Pydantic Validation:** Validating structured AI responses against predefined data models and constraints.
6. **Strict JSON Schema:** Constraining the model's response to a specified JSON structure.

## Practical Implementation

Created an `AssistantResponse` Pydantic model containing:

- `answer`: The AI-generated answer.
- `confidence`: A confidence estimate between 0 and 1.
- `sources`: A list of supporting references.

Implemented the `answer_question()` function to:

- Send customer questions to the Groq API.
- Request structured responses using strict JSON Schema.
- Prevent the model from inventing source references.
- Return an `AssistantResponse` object validated by Pydantic.

Integrated the function into the main CLI application.

Updated the CLI to display:

- The AI-generated answer.
- The confidence estimate as a percentage.
- Supporting sources when available.
- A clear message when no external sources are provided.

Updated the project README with installation instructions, features, available commands, project structure and current limitations.

## Testing

Tested the assistant with questions about:

- Artificial intelligence.
- The difference between APIs and SDKs.
- Python programming.

Also tested a question requiring exact OneGas delivery information that was not available to the assistant.

Verified that the assistant acknowledged when it did not have the requested information.

Performed regression tests on:

- Customer complaint summarization.
- Ordinary complaint classification.
- Structured complaint classification.
- General question answering.
- CLI exit functionality.

Verified Python compilation and Git whitespace checks.

## Key Lessons

- Structured responses make AI outputs easier for applications to process.
- Pydantic provides application-side validation of model responses.
- Confidence estimates from language models are not guaranteed to represent actual accuracy.
- Source references must not be fabricated.
- An empty source list is appropriate when no supporting references have been supplied or retrieved.
- A model's general knowledge is not the same as a verifiable external source.
- Testing new functionality should not break existing application features.
- Documentation is an important part of building maintainable software.

## Challenges Encountered

Initially used an incorrect variable name when integrating the question-answering function into the CLI.

Resolved the issue by using the existing `question` variable.

Also identified the importance of removing temporary testing files and reviewing code changes before committing.

## Current Project Limitations

- The assistant does not yet retrieve information from external documents or a company knowledge base.
- General answers rely on the language model's existing knowledge.
- Confidence estimates are not calibrated probabilities.
- Sources are not automatically retrieved or independently verified.
- AI-generated answers may require human review.

## Final Project Progress

The CLI assistant now supports:

- General AI question answering with structured responses.
- Confidence estimates.
- Source-reference fields.
- Customer complaint summarization.
- Ordinary complaint classification.
- Structured complaint classification with Pydantic validation.
- Clear CLI output and project documentation.

# Day 7 — Week 1 Demo

## Learning Objectives

Demonstrate the CLI AI assistant, verify its core functionality, explain its architecture and consolidate the concepts learned during Week 1.

## Practical Demonstrations

Successfully demonstrated three major application features:

### 1. General Question Answering

Tested the assistant with:

"What is the difference between an API and an SDK?"

The assistant returned:
- A relevant explanation.
- A structured response.
- A confidence estimate of 90%.
- An empty source list because no external sources were provided.

### 2. Customer Complaint Summarization

Tested the `/summarize` command with a complaint about an undelivered gas order and poor customer-care communication.

The assistant successfully captured:
- The delayed delivery.
- Previous attempts to contact customer care.
- The absence of a clear update.
- The customer's frustration.

### 3. Structured Complaint Classification

Tested `/classify-structured` with a complaint about unreliable delivery riders.

The assistant returned:
- Category: Service Complaint.
- Confidence: 0.9.
- A relevant explanation.
- Urgent: false.

All three demonstrations produced the expected results.

## Concepts Consolidated

1. **Application Architecture:** Understood the flow from CLI input through the OpenAI Python SDK and Groq API to structured responses, Pydantic validation and final output.
2. **Environment Management:** Reviewed the roles of uv, `.venv`, `pyproject.toml`, `uv.lock`, `.env` and python-dotenv.
3. **Prompt Engineering:** Distinguished zero-shot prompting from few-shot prompting and understood why examples do not constitute model fine-tuning.
4. **Structured Outputs:** Understood how JSON Schema constrains generated responses and how Pydantic validates returned data.
5. **Hallucination Prevention:** Learned why prompts alone cannot guarantee factual accuracy and why applications need reliable external information sources.
6. **RAG:** Understood how retrieval can provide relevant information to an LLM before it generates an answer.
7. **Data Integration:** Recognised that live transactional information, such as customer order status, may require database or API integration rather than document retrieval alone.

## Documentation

Updated `README.md` with an Example Runs section containing three actual demonstrations:

- General question answering.
- Customer complaint summarization.
- Structured complaint classification.

Preserved the existing project documentation and limitations.

## Challenges and Lessons

The most challenging areas were understanding how structured outputs and JSON Schema work together, and how the assistant distinguishes general questions from questions it cannot reliably answer.

Key lessons:

- Valid JSON does not necessarily contain correct information.
- Pydantic validation does not establish factual accuracy.
- Model-generated confidence scores are not calibrated probabilities.
- An AI assistant should acknowledge when required information is unavailable.
- Reliable AI applications need appropriate data sources and validation mechanisms.

## Week 1 Assessment

| Assessment Category | Score |
|---|---:|
| Conceptual Understanding | 23/25 |
| Practical Implementation | 34/35 |
| Independent Problem-Solving | 17/20 |
| Technical Explanation | 9/10 |
| Documentation and GitHub | 10/10 |
| **Total** | **93/100** |

## Week 1 Final Progress

Successfully demonstrated the CLI AI assistant and consolidated the foundational concepts covered during Week 1.

The project currently supports general question answering, customer complaint summarization, complaint classification and structured responses validated with Pydantic.

The next development stages will progressively introduce backend development, external knowledge retrieval, testing, monitoring and deployment.

**Week 1 Status: COMPLETED**
**Assessment: 93/100**

# Day 8 — PydanticAI: Building Typed AI Agents

## Learning Objectives

Understand PydanticAI and how it simplifies building typed AI agents. Learn how to define expected outputs, implement custom validators and use retry mechanisms to improve the reliability of AI applications.

## Practical Implementation

Created a new module:

`src/ai_assistant/agents.py`

Implemented a customer complaint classification agent using PydanticAI and Groq.

### 1. Defined a Typed Output Model

Created `AgentCustomerComplaint` using Pydantic's `BaseModel`.

The model defines:
- `category`: Restricted to five predefined complaint categories using `Literal`.
- `confidence`: A floating-point value between 0 and 1.
- `reason`: An explanation of the classification.
- `urgent`: A Boolean indicating whether the complaint requires urgent attention.

Used `ConfigDict(extra="forbid")` to reject unexpected fields.

### 2. Implemented Pydantic Model Validation

Added a model-level validator using `@model_validator(mode="after")`.

The validator checks that an urgent complaint includes a non-empty reason.

Tested it with an invalid model instance and confirmed that Pydantic raised a `ValidationError`.

### 3. Built a PydanticAI Agent

Created `create_customer_complaint_agent()` using:

- PydanticAI's `Agent`.
- Groq's `openai/gpt-oss-20b` model.
- `AgentCustomerComplaint` as the expected output type.
- Instructions for classifying complaints and determining urgency.

Used `output_type` to define the agent's expected structured response.

### 4. Implemented an Output Validator

Added an `@agent.output_validator` function to perform additional checks on the agent's output.

The validator examines urgent classifications and checks whether the explanation contains relevant urgency indicators.

When the validation condition fails, it raises `ModelRetry`, asking the agent to generate another response.

### 5. Integrated the Agent into the CLI

Added the `/agent-classify` command to the existing application.

The command:
1. Accepts a customer complaint.
2. Creates the PydanticAI agent.
3. Sends the complaint to the agent.
4. Receives and validates the structured output.
5. Displays the result as formatted JSON.

Preserved the existing CLI commands and functionality.

## Practical Demonstrations

### 1. Gas Leakage Complaint

Tested the agent with:

"My gas cylinder is leaking inside my kitchen. I am worried it could cause a fire."

The agent returned:

- Category: Product Complaint.
- Confidence: 0.99.
- Urgent: true.
- A reason explaining the potential safety risk.

### 2. Delivery Complaint

Tested `/agent-classify` with a complaint about delayed gas delivery, unsuccessful customer-care contact and unreliable riders.

The agent returned:

- Category: Delivery Delay.
- Confidence: 0.85.
- Urgent: false.
- An explanation identifying the delivery delay as the main issue.

### 3. Controlled Retry Experiment

Created a temporary test script to demonstrate PydanticAI's retry mechanism.

Configured an output validator to reject the first response deliberately using `ModelRetry`.

Observed:

- First validation attempt: Rejected.
- Second validation attempt: Accepted.
- Final output: Valid structured complaint classification.

This confirmed that `ModelRetry` requests another model response instead of immediately terminating the agent's execution.

The temporary test scripts were removed after the experiment.

## Concepts Consolidated

1. **Pydantic vs PydanticAI:** Pydantic provides data modelling and validation, while PydanticAI provides a framework for building AI agents and managing model interactions.
2. **AI Agents:** An agent can use an LLM to perform a task and may also use tools, dependencies and external information.
3. **Typed Outputs:** `output_type` defines the expected structure of an agent's final response.
4. **Model Validators:** Pydantic model validators enforce custom rules involving model data.
5. **Output Validators:** PydanticAI output validators perform additional checks on completed agent outputs.
6. **ModelRetry:** Raises a validation-related retry request so the agent can attempt to produce an acceptable response.
7. **Retry Limits:** Retries are bounded. A failed response is not guaranteed to become valid after another attempt.

## Challenges and Lessons

The important distinction was understanding when to use a Pydantic model validator and when to use a PydanticAI output validator.

Key lessons:

- Type validation and business-rule validation solve different problems.
- PydanticAI can manage structured output validation and retry behaviour.
- A retry mechanism improves the opportunity to recover from invalid output but does not guarantee correctness.
- Model-generated confidence scores are not calibrated probabilities.
- Keyword-based validation is a simple heuristic, not a reliable way to determine whether a safety emergency exists.
- AI classification must not replace appropriate human judgement or emergency response procedures.

## Documentation

Updated `README.md` to include:

- PydanticAI in the technology stack.
- The new `agents.py` module.
- The `/agent-classify` command.
- A PydanticAI classification example.
- An explanation of typed outputs, validators and retry behaviour.
- The limitations of the urgency validation heuristic.

## Verification

- Confirmed PydanticAI installation.
- Verified Groq API integration.
- Tested Pydantic model validation.
- Successfully executed the agent.
- Successfully integrated the agent into the CLI.
- Demonstrated a controlled validation retry.
- Ran `uv run python -m compileall src/ai_assistant` successfully.
- Ran `git diff --check` successfully.

## Knowledge Assessment

Knowledge checks completed: 39.5/40 (98.75%).

Final practical and overall assessment: Pending.

## Day 8 Progress

Successfully implemented a typed customer complaint classification agent using PydanticAI and integrated it into the existing CLI application.

The application now demonstrates both direct LLM integration using the OpenAI Python SDK and agent-based interaction using PydanticAI.

# Day 9 — Tool Use: Giving AI Agents the Ability to Take Action

## Learning Objectives

Understand how AI agents interact with external Python functions through tool calling.

Learn how to register Python functions as tools, understand tool schemas and arguments, enable agents to select appropriate tools, and handle tool execution results.

The objectives for today were to:

- Understand the difference between generating a response and requesting a tool call.
- Understand how an LLM selects tools.
- Learn how PydanticAI registers and executes Python functions as tools.
- Understand tool schemas, arguments and type hints.
- Implement a calculator tool.
- Implement a company knowledge search tool.
- Enable an agent to use multiple tools.
- Understand how to inspect tool execution history.
- Recognize the limitations of basic keyword-based search.

## Concepts Learned

### 1. Tool Calling

Tool calling, also known as function calling, allows an AI model to request that an application execute an external function.

Instead of generating an answer directly, the model can produce a structured request specifying the tool to use and the arguments required.

### 2. Model Response vs. Tool Call

A normal model response is generated directly for the user.

A tool call is a structured request from the model asking the application to execute a particular function.

The application executes the function and returns its result to the model before the final response is generated.

### 3. Why the LLM Does Not Execute Python Directly

An LLM does not directly access the application's Python runtime.

It generates a structured tool request, while the application is responsible for executing the corresponding Python function and returning its result.

This separates the model's decision-making from the application's execution responsibilities.

### 4. Tool Schemas

PydanticAI uses information about registered functions to describe available tools to the model.

This includes:

- Function names.
- Parameter names.
- Type hints.
- Function descriptions and docstrings.

These details help the model understand what a tool does and what arguments it should provide.

### 5. PydanticAI Tool Registration

Learned the difference between registering a regular Python function using `agent.tool_plain()` and using `agent.tool()` for functions that require a `RunContext`.

Used `agent.tool_plain()` because the calculator and search functions do not require execution context.

### 6. Literal Type

Used Python's `Literal` type to restrict calculator operations to a predefined set of values.

This helps prevent unsupported operation names from being accepted.

### 7. Tool Execution History

Learned to distinguish between:

- `ToolCallPart`: Represents the model's request to execute a tool.
- `ToolReturnPart`: Represents the result returned by the executed tool.

Inspected the agent's message history to verify that the tools were actually executed.

### 8. Keyword Search vs. Semantic Search

Keyword search looks for matching words or text within stored information.

Semantic search retrieves information based on meaning and context rather than relying only on exact word matches.

Semantic search can handle synonyms and differently phrased questions more effectively than basic keyword matching.

### 9. Trusting Tool Results

Tool results should not automatically be treated as correct.

Tools can return outdated information, contain implementation errors, produce irrelevant results or retrieve untrusted external content.

An AI application should apply appropriate validation and verification before relying on tool results.

## Practical Implementation

Created a new module:

`src/ai_assistant/tools.py`

Implemented two Python functions that can be registered as PydanticAI tools.

### 1. Calculator Tool

Implemented a `calculate()` function supporting four mathematical operations:

- Addition.
- Subtraction.
- Multiplication.
- Division.

The function accepts:

- `operation`: The mathematical operation.
- `a`: The first numerical value.
- `b`: The second numerical value.

Used `Literal` to restrict the operation argument to:

- `add`
- `subtract`
- `multiply`
- `divide`

Added error handling for division by zero and unsupported operations.

### 2. Company Knowledge Search Tool

Created a `COMPANY_KNOWLEDGE` dictionary containing demonstration information about:

- Customer support operating hours.
- Delivery policy.
- Payment policy.

Implemented `search_company_knowledge()` to retrieve potentially relevant information using individual query keywords.

The search function also handles empty queries and returns a message when no relevant information is found.

**Important:** The company knowledge entries are fictional demonstration data created for this learning exercise. They are not verified OneGas policies.

### 3. PydanticAI Integration

Registered the two Python functions using:

- `agent.tool_plain(calculate)`
- `agent.tool_plain(search_company_knowledge)`

Updated the agent instructions to explain when each tool should be used.

The agent can now select the calculator for mathematical requests and the search tool for company-related questions.

It can also use both tools when a single request requires calculations and information retrieval.

## Practical Demonstrations

### 1. Calculator Tool

Tested the calculator with:

`What is 25 multiplied by 1250?`

The agent selected the calculator tool and supplied:

- Operation: multiply.
- First value: 25.
- Second value: 1250.

The tool returned:

`31250.0`

The agent then generated the final answer.

### 2. Company Knowledge Search

Tested the search tool with:

`What are the customer support operating hours?`

The agent selected `search_company_knowledge()` and retrieved the demonstration operating-hours information.

The returned information stated:

8:00 AM to 6:00 PM, Monday to Saturday.

### 3. Multiple Tool Calling

Tested the agent with:

`I purchased 25 kg of gas at 1250 naira per kg. How much did I spend, and what are the customer support operating hours?`

The agent selected two tools:

1. `search_company_knowledge()` to retrieve the operating-hours information.
2. `calculate()` to calculate the total cost.

The calculator returned:

`31250.0`

The agent successfully combined both results in its final response.

### 4. Tool Execution Verification

Inspected the PydanticAI message history.

Confirmed that:

- `ToolCallPart` contained the tool name and arguments requested by the model.
- `ToolReturnPart` contained the result returned by the Python function.

This confirmed that the application executed the tools rather than simply generating an answer without tool execution.

## Challenges Encountered

### 1. Tool Registration Error

Initially attempted to register the calculator using `@agent.tool`.

PydanticAI raised a `UserError` because the function did not have the required `RunContext` parameter.

Resolved this by using `agent.tool_plain()`, which supports ordinary Python functions that do not require execution context.

### 2. Unsupported Calculator Operation

The model initially supplied `multiplication` instead of the expected `multiply`.

Resolved this by restricting the operation argument with Python's `Literal` type.

### 3. Search Matching Limitations

The initial search implementation compared the entire user query against the stored knowledge entries.

A differently phrased question did not produce a matching result.

Improved the implementation to compare individual query words against the knowledge entries.

However, this introduced another limitation: common words could match multiple entries and return irrelevant information.

This demonstrated why basic keyword matching is not equivalent to semantic search.

### 4. Multiple Tool Selection

Tested a request requiring both mathematical calculation and information retrieval.

The agent successfully selected and executed both tools, demonstrating that one request can involve multiple tool calls.

## Key Lessons

- An AI model can request a tool call, but the application executes the Python function.
- Tool schemas help models understand available functions and their expected arguments.
- Type hints and docstrings contribute to tool descriptions.
- `Literal` restricts accepted values to predefined choices.
- `ToolCallPart` and `ToolReturnPart` represent different stages of tool execution.
- PydanticAI can manage tool execution and return results to the model.
- An agent can use multiple tools to handle one request.
- Keyword matching has limitations when users phrase questions differently.
- Semantic search can improve information retrieval by considering meaning.
- Tool results should be validated and evaluated rather than automatically trusted.

## Documentation

Updated `README.md` to include:

- Tool calling in the project features.
- The new `tools.py` module in the project structure.
- Calculator and company knowledge search tools.
- Examples demonstrating individual and multiple tool execution.
- An explanation of how tool calling works.
- Current limitations of keyword-based search.

## Verification

Successfully tested:

- Calculator addition, subtraction, multiplication and division.
- Division-by-zero handling.
- Unsupported calculator operations.
- Empty search queries.
- Successful keyword searches.
- Searches with no matching information.
- Calculator-only requests.
- Company knowledge search requests.
- Requests requiring both tools.
- Actual tool execution through PydanticAI message history.


## Knowledge Assessment

Final knowledge assessment: 25/25 (100%).

Demonstrated understanding of:

- Model responses versus tool calls.
- Separation between the LLM and Python execution.
- Tool schemas and function descriptions.
- Keyword search versus semantic search.
- The importance of validating tool results.

## Day 9 Progress

Successfully implemented two Python tools and integrated them with PydanticAI.

The agent can independently select the calculator and company knowledge search tools and combine their results when handling a request requiring both.

The project now demonstrates typed AI agents with structured outputs, custom validation, retry mechanisms and external Python tool execution.

# Day 10 — Context Engineering

## Objective

Understand context engineering, implement versioned prompt management, and build a reusable context builder for the PydanticAI tool agent.

## Concepts Learned

- Difference between prompt engineering and context engineering.
- Static context versus dynamic context.
- Prompt versioning and external prompt management.
- Context construction and information selection.
- Conversation history versus additional context.
- Why irrelevant context can introduce noise, increase token consumption, and reduce response quality.

## Implementation

Created `prompts/tool_agent_v1.txt` to store the tool agent's static instructions outside the Python source code.

Created `src/ai_assistant/context.py` with two functions:

- `load_prompt()`: Loads versioned prompt instructions.
- `build_context()`: Combines the current user message with optional additional context and conversation history.

Updated `agents.py` to load the external prompt and use the context builder before executing the tool agent.

Created `tests/test_context.py` to verify prompt loading and context construction.

Installed pytest as a development dependency using uv.

## Verification

Successfully verified:

- External prompt loading.
- Context construction with additional information.
- Context construction without optional information.
- Context construction with conversation history and additional information.
- Tool agent initialization.
- Live calculator tool execution through the integrated agent.
- Python compilation.
- Git whitespace checks.

Automated test results: 3 passed.

## Knowledge Assessment

Final knowledge assessment: 100%.

Demonstrated understanding of:

- Why prompts should be separated from application logic.
- The distinction between conversation history and additional context.
- The importance of excluding irrelevant context.
- How a context builder assembles information for an AI agent.

## Key Lessons

- Prompt engineering focuses on instructions, while context engineering manages the broader information supplied to an LLM.
- Versioned prompts improve maintainability, reuse, comparison, and testing.
- Conversation history provides continuity between interactions.
- Additional context supplies relevant supporting information.
- More context does not automatically produce better answers.
- Context builders help separate information preparation from agent execution.

## Day 10 Progress

Implemented a reusable context-building component and integrated external prompt management into the PydanticAI tool agent.

The application now separates static instructions from dynamic request context and includes automated tests for the new functionality.

## Day 11 — Workflows vs Agents

**Topic:** Workflows vs Agents
**Date:** January 1, 2027

### What I learned

- A workflow follows a predefined execution path, while an agent can make bounded decisions dynamically to achieve a goal.
- Chaining connects multiple operations, allowing the output of one stage to become the input of another.
- Routing directs incoming requests to the appropriate workflow, agent, or handler.
- Workflows and agents can work together: workflows provide structure and control, while agents provide autonomy within defined boundaries.
- Breaking complex tasks into smaller stages improves modularity, testability, and diagnosability. However, errors can propagate between stages, so validation and evaluation remain important.

### What I built

- Implemented a complaint-processing workflow that chains customer-message summarisation and structured classification.
- Created a request router that directs complaints, calculator requests, knowledge requests, and general questions to their respective handlers.
- Integrated the router into the CLI.
- Added automated tests for workflow execution, failure handling, and request routing.

### Testing

- Python compilation: passed.
- Automated tests: 12 passed.
- `git diff --check`: passed.

### Key lesson

A reliable AI application does not need to delegate every decision to an LLM. Explicit workflows and routing provide predictable control, while agents can handle tasks that benefit from bounded autonomy.
