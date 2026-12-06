# Day 1 — AI Engineering Foundations

**Date:** December 5, 2026

## Topic
AI Engineering Foundations — Professional Environment Setup.

## Learning Objectives
- Understand the AI engineering roadmap.
- Understand the role of an AI engineer.
- Learn the purpose of Python, Git, VS Code and uv.
- Configure a professional Python development environment.
- Initialize a Python project.
- Create the first Git commit.

## Environment Setup

| Tool | Version |
|---|---|
| Python | 3.12.16 |
| Git | 2.53.0 |
| VS Code | 1.148.0 |
| uv | 0.13.10 |

## Project Created

`ai-assistant`

Location: `~/AI-Accelerator/ai-assistant`

## Practical Work Completed

1. Installed Python 3.12.16 using uv without replacing system Python 3.14.4.
2. Initialized a Python project using `uv init`.
3. Configured Python 3.12 using `uv python pin 3.12`.
4. Created a virtual environment.
5. Inspected `pyproject.toml`, `uv.lock`, and `.python-version`.
6. Created and executed a command-line application.
7. Configured `.gitignore`.
8. Initialized Git and renamed the default branch to `main`.
9. Created the first Git commit.
10. Verified dependency synchronization using `uv sync`.

## First Application

```python
def main() -> None:
    print("Hello from ai-assistant!")
```

Execution:

```bash
uv run ai-assistant
```

Output:

```text
Hello from ai-assistant!
```

## First Git Commit

**Commit:** `7a96ab2`

**Message:** Initial commit: set up AI assistant project.

## Key Concepts Learned

- AI engineering combines software engineering, AI models, data, infrastructure and APIs to build reliable AI-powered applications.
- Virtual environments isolate project dependencies.
- `pyproject.toml` contains project metadata, dependencies and configuration.
- `uv.lock` records resolved dependency versions.
- `.python-version` specifies the Python version uv should select.
- Git tracks changes and maintains project history.
- `.gitignore` prevents unnecessary files from being tracked.
- `uv sync` synchronizes the project environment with its configuration and lockfile.

