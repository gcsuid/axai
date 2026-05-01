from llm import run_llm

def planner_agent(app_idea):
    prompt = f"""
    You are a senior software architect.

    Break down the following app idea into clear development steps:
    {app_idea}

    Include:
    - Features
    - Tech stack
    - Step-by-step implementation plan
    """
    return run_llm(prompt)


def developer_agent(plan):
    prompt = f"""
    You are a Python developer.

    Based on this plan:
    {plan}

    Write clean, modular, production-ready Python code.
    """
    return run_llm(prompt)


def tester_agent(code):
    prompt = f"""
    You are a software tester.

    Analyze this code:
    {code}

    Identify:
    - Bugs
    - Edge cases
    - Improvements
    """
    return run_llm(prompt)


def reviewer_agent(code):
    prompt = f"""
    You are a senior code reviewer.

    Improve this code:
    {code}

    Focus on:
    - Readability
    - Performance
    - Best practices
    """
    return run_llm(prompt)