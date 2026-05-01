# AXAI — AI-Powered App Builder

> An autonomous multi-agent system that plans, develops, tests, and reviews application code using local LLMs.

## Overview

AXAI is a lightweight Python framework that simulates a software development team using specialized AI agents. Given a simple app idea, it automatically generates a development plan, writes production-ready Python code, identifies potential bugs and edge cases, and performs a final code review — all powered by a local LLM via Ollama.

## Architecture

The project follows a **multi-agent workflow** pattern with four specialized agents:

| Agent | Role | Responsibility |
|-------|------|----------------|
| **Planner** | Senior Software Architect | Breaks down app ideas into features, tech stack, and implementation steps |
| **Developer** | Python Developer | Writes clean, modular, production-ready Python code based on the plan |
| **Tester** | Software Tester | Analyzes code for bugs, edge cases, and potential improvements |
| **Reviewer** | Senior Code Reviewer | Refines code for readability, performance, and best practices |

## Project Structure

```
├── main.py       # Entry point — accepts an app idea and runs the full workflow
├── workflow.py   # Orchestrates the agent pipeline (Plan → Develop → Test → Review)
├── agents.py     # Defines the four specialized agent prompts
└── llm.py        # LLM configuration using LangChain + Ollama
```

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.com/) installed and running locally
- `qwen2.5:0.5b` model pulled via Ollama:
  ```bash
  ollama pull qwen2.5:0.5b
  ```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/gcsuid/axai.git
   cd axai
   ```

2. Install dependencies:
   ```bash
   pip install langchain-community rich
   ```

3. Ensure Ollama is running on your local machine.

## Usage

Run the builder with an app idea:

```bash
python main.py
```

By default, it builds a **FastAPI Todo REST API**. To customize, edit the `idea` variable in `main.py`:

```python
idea = "Your custom app idea here"
```

### Example Output

The workflow executes in four color-coded stages:

```
Step 1: Planning...
  → Feature list, tech stack, and implementation roadmap

Step 2: Developing...
  → Generated Python source code

Step 3: Testing...
  → Bug reports, edge case analysis, and improvement suggestions

Step 4: Reviewing...
  → Refactored, production-ready final code
```

## Tech Stack

| Component | Technology |
|-----------|------------|
| LLM Backend | [Ollama](https://ollama.com/) (Qwen 2.5 0.5B) |
| LLM Framework | [LangChain Community](https://python.langchain.com/) |
| Terminal UI | [Rich](https://rich.readthedocs.io/) |

## Customization

### Switching LLM Models

Edit `llm.py` to use a different Ollama model:

```python
llm = Ollama(model="your-model-name")
```

Popular alternatives: `llama3`, `mistral`, `codellama`, `deepseek-coder`

### Adding New Agents

Extend `agents.py` with new agent functions following this pattern:

```python
def your_agent(input_data):
    prompt = f"""
    You are a [role].
    
    Task description:
    {input_data}
    """
    return run_llm(prompt)
```

Then wire it into the pipeline in `workflow.py`.

## How It Works

1. **main.py** passes the user's app idea to `build_app()`
2. **workflow.py** runs the four-stage pipeline sequentially
3. Each **agent** in `agents.py` crafts a specialized system prompt and calls the LLM
4. **llm.py** handles the actual inference via LangChain's Ollama integration
5. Results are printed with styled formatting using Rich

## License

This project is open-source. Feel free to modify and extend for your own use cases.

## Acknowledgments

Built with [LangChain](https://www.langchain.com/) and [Ollama](https://ollama.com/) for running large language models locally.
