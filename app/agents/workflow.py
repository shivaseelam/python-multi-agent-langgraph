
from langgraph.graph import StateGraph

def planner(state):
    return {"plan": f"Plan for {state['input']}", "retry": state.get("retry", 0)}

def executor(state):
    return {"result": f"Executed {state['plan']}"}

def evaluator(state):
    return {"evaluation": "PASS" if "Executed" in state["result"] else "FAIL"}

def decision(state):
    if state["evaluation"] == "FAIL" and state["retry"] < 2:
        state["retry"] += 1
        return "retry"
    return "end"

def build():
    g = StateGraph(dict)

    g.add_node("planner", planner)
    g.add_node("executor", executor)
    g.add_node("evaluator", evaluator)

    g.set_entry_point("planner")

    g.add_edge("planner", "executor")
    g.add_edge("executor", "evaluator")

    g.add_conditional_edges("evaluator", {
        "retry": "planner",
        "end": "__end__"
    })

    return g.compile()

app = build()

def run_workflow(data):
    return app.invoke({"input": str(data)})
