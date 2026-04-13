from langgraph.graph import StateGraph, END

from app.state import GraphState

# Agents
from agents.anonymizer import anonymize_code
from agents.understanding_agent import understanding_agent
from agents.ir_normalizer import normalize_ir
from agents.code_generator import generate_code
from agents.validator import validate_code
from agents.correction_agent import correct_code


def should_correct(state: GraphState):
    """
    Decide whether to trigger correction loop
    """

    if state.get("needs_correction") and state.get("iteration", 0) < 2:
        return "correct"
    return "end"


def build_graph():
    workflow = StateGraph(GraphState)

    # 🔹 Nodes
    workflow.add_node("anonymizer", anonymize_code)
    workflow.add_node("understanding", understanding_agent)
    workflow.add_node("normalizer", normalize_ir)
    workflow.add_node("generator", generate_code)
    workflow.add_node("validator", validate_code)
    workflow.add_node("corrector", correct_code)

    # 🔹 Entry
    workflow.set_entry_point("anonymizer")

    # 🔹 Flow
    workflow.add_edge("anonymizer", "understanding")
    workflow.add_edge("understanding", "normalizer")
    workflow.add_edge("normalizer", "generator")
    workflow.add_edge("generator", "validator")

    # 🔁 Conditional loop
    workflow.add_conditional_edges(
        "validator",
        should_correct,
        {
            "correct": "corrector",
            "end": END
        }
    )

    workflow.add_edge("corrector", "validator")

    return workflow.compile()