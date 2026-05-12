from backend.agents.planner_agent import plan_task
from backend.agents.retrieval_agent import retrieve_information
from backend.agents.analysis_agent import analyze_information
from backend.agents.decision_agent import make_decision


def run_agent_workflow(task: str) -> dict:
    steps = []
    plan = plan_task(task)
    steps.extend(plan)

    docs = retrieve_information(task)
    analysis = analyze_information(docs)
    decision = make_decision(analysis)

    result = f"Анализ: {analysis} Решение: {decision}"

    return {
        "result": result,
        "steps": steps
    }