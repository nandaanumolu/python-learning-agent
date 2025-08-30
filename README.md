# Python Learning Agent

This project contains an ADK-based agent designed to act as a Python programming tutor.

## Description

The `python_learning_agent` is a conversational agent that can:
- Answer questions about Python programming concepts.
- Execute Python code snippets provided by the user.
- Analyze the output and errors of the code.
- Provide explanations and suggest corrections for errors.

## Core Components

- **`agent.py`**: Defines the main `LlmAgent` and its custom tool.
- **`run_python_code` (Custom Tool)**: A tool that allows the agent to safely execute Python code in a separate process and analyze its output.

## How to Use

This agent can be run using the ADK framework. You can interact with it through a command-line interface or integrate it into a larger application.

To test the agent locally, you can run the `agent.py` file directly:

```bash
python python_learning_agent/agent.py
```

This will start a simple interactive console where you can chat with the agent.
