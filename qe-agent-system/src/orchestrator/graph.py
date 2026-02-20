from langgraph.graph import StateGraph, END
from pydantic_ai import Agent

from .state import AgentState, TestPlan, ReviewResult
from ..utils.loader import load_agent_config, render_prompt
from ..tools.playwright_runner import PlaywrightRunner


# ── Node Functions ──────────────────────────────────────────────────

async def ba_node(state: AgentState):
    """
    The Business Analyst: translates a human requirement into
    a structured TestPlan (JSON) that downstream agents can consume.
    """
    config = load_agent_config("business_analyst")

    context_data = {
        "role": config.get("role", "Business Analyst"),
        "specialization": config.get("specialization", "Requirements Analysis"),
        "task_description": state["task"],
    }

    system_prompt = render_prompt("business_analyst", "v1", context_data)

    ba_agent = Agent(
        model=config.get("model", "gpt-4o"),
        system_prompt=system_prompt,
        output_type=TestPlan,
    )

    result = await ba_agent.run(
        f"Analyze this requirement and produce test scenarios:\n{state['task']}"
    )

    return {
        "test_scenarios": result.output.scenarios,
        "status": "scenarios_ready",
    }


async def automation_tester_node(state: AgentState):
    """
    The Automation Tester: takes structured test scenarios and
    produces executable Playwright test code.
    """
    config = load_agent_config("automation_tester")

    # Build the context the prompt template needs
    scenarios_text = "\n".join(
        f"- {s.title}: {', '.join(s.steps)} → expect: {s.expected_result}"
        for s in state["test_scenarios"]
    )

    context_data = {
        "role": config.get("role", "Automation Tester"),
        "specialization": config.get("specialization", "Test Automation"),
        "task_description": state["task"],
        "scenarios": scenarios_text,
        "framework": "Playwright",
    }

    # If the reviewer sent the code back, include the feedback
    if state.get("review_feedback"):
        context_data["feedback"] = state["review_feedback"]

    system_prompt = render_prompt("automation_tester", "v1", context_data)

    tester_agent = Agent(
        model=config.get("model", "gpt-4o"),
        system_prompt=system_prompt,
    )

    result = await tester_agent.run(
        f"Write Playwright Python tests for these scenarios:\n{scenarios_text}"
    )

    # Extract the code block from the response (strip markdown fences if present)
    code = result.output
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0].strip()
    elif "```" in code:
        code = code.split("```")[1].split("```")[0].strip()

    return {
        "generated_code": code,
        "status": "code_ready",
    }


async def senior_reviewer_node(state: AgentState):
    """
    Evaluates the generated code for quality, logic, and coverage.
    """
    config = load_agent_config("senior_reviewer")

    context_data = {
        "role": config.get("role", "Senior Reviewer"),
        "specialization": config.get("specialization", "Code Quality"),
        "requirement": state["task"],
        "scenarios": [s.title for s in state["test_scenarios"]],
        "code": state["generated_code"],
    }

    system_prompt = render_prompt("senior_reviewer", "v1", context_data)

    reviewer_agent = Agent(
        model=config.get("model", "gpt-4o"),
        system_prompt=system_prompt,
        output_type=ReviewResult,
    )

    result = await reviewer_agent.run(
        "Review the code for accuracy and best practices."
    )

    new_iterations = state["iterations"] + 1

    return {
        "review_feedback": result.output.critique if not result.output.is_approved else None,
        "status": "approved" if result.output.is_approved else "rejected",
        "iterations": new_iterations,
    }


async def execution_node(state: AgentState):
    """
    Runs the generated Playwright code in a sandboxed subprocess
    and captures the result.
    """
    if not state["generated_code"]:
        return {"status": "failed", "test_execution_logs": "No code found to run."}

    runner = PlaywrightRunner()
    result = runner.run_test_string(state["generated_code"])

    return {
        "test_execution_logs": result.output if result.success else result.error_message,
        "status": "execution_complete",
    }


# ── Routing Logic ──────────────────────────────────────────────────

def should_continue(state: AgentState):
    """
    Decision logic: loop back for fixes or finish.
    Safety break after 3 iterations to control cost.
    """
    if state["iterations"] > 3:
        return END

    if state["status"] == "rejected":
        return "automation_tester"

    return END


# ── Graph Assembly ─────────────────────────────────────────────────

def build_qe_workflow():
    workflow = StateGraph(AgentState)

    workflow.add_node("business_analyst", ba_node)
    workflow.add_node("automation_tester", automation_tester_node)
    workflow.add_node("execution_engine", execution_node)
    workflow.add_node("senior_reviewer", senior_reviewer_node)

    workflow.set_entry_point("business_analyst")
    workflow.add_edge("business_analyst", "automation_tester")
    workflow.add_edge("automation_tester", "execution_engine")
    workflow.add_edge("execution_engine", "senior_reviewer")

    workflow.add_conditional_edges(
        "senior_reviewer",
        should_continue,
        {
            "automation_tester": "automation_tester",
            END: END,
        },
    )

    return workflow.compile()
