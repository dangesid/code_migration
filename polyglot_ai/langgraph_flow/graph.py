from langgraph.graph import StateGraph, END

from app.state import GraphState

# Import agents
from agents.parser import parse_code
from agents.context_builder import build_context
from agents.ir_generator import generate_ir
from agents.semantic_mapper import map_semantics
from agents.code_generator import generate_code
from agents.validator import validate_code


def build_graph():
    workflow = StateGraph(GraphState)

    # ✅ Wrap nodes (IMPORTANT for LangGraph)
    workflow.add_node("parser", lambda state: parse_code(state))
    workflow.add_node("context", lambda state: build_context(state))
    workflow.add_node("ir_generator", lambda state: generate_ir(state))
    workflow.add_node("semantic_mapper", lambda state: map_semantics(state))
    workflow.add_node("code_generator", lambda state: generate_code(state))
    workflow.add_node("validator", lambda state: validate_code(state))

    # Flow
    workflow.set_entry_point("parser")

    workflow.add_edge("parser", "context")
    workflow.add_edge("context", "ir_generator")
    workflow.add_edge("ir_generator", "semantic_mapper")
    workflow.add_edge("semantic_mapper", "code_generator")
    workflow.add_edge("code_generator", "validator")
    workflow.add_edge("validator", END)

    return workflow.compile()