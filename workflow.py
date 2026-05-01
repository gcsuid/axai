from agents import planner_agent, developer_agent, tester_agent, reviewer_agent
from rich import print

def build_app(app_idea):
    print("[bold cyan]Step 1: Planning...[/bold cyan]")
    plan = planner_agent(app_idea)
    print(plan)

    print("\n[bold green]Step 2: Developing...[/bold green]")
    code = developer_agent(plan)
    print(code)

    print("\n[bold yellow]Step 3: Testing...[/bold yellow]")
    test_report = tester_agent(code)
    print(test_report)

    print("\n[bold magenta]Step 4: Reviewing...[/bold magenta]")
    final_code = reviewer_agent(code)
    print(final_code)

    return final_code