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
