from app.state import GraphState


def normalize_ir(state: GraphState) -> GraphState:
    """
    Standardizes IR structure to avoid LLM inconsistencies
    """

    ir = state.get("ir", {})

    # Ensure all keys exist
    normalized = {
        "functions": ir.get("functions", []),
        "loops": ir.get("loops", []),
        "conditions": ir.get("conditions", []),
        "calls": ir.get("calls", [])
    }

    # 🔧 Normalize loops
    for loop in normalized["loops"]:
        loop.setdefault("type", "for")
        loop.setdefault("iterator", "")
        loop.setdefault("range", "")
        loop.setdefault("body", [])

    # 🔧 Normalize functions
    for func in normalized["functions"]:
        func.setdefault("name", "")
        func.setdefault("params", [])
        func.setdefault("body", [])

    # 🔧 Normalize conditions
    for cond in normalized["conditions"]:
        cond.setdefault("condition", "")
        cond.setdefault("body", [])
        cond.setdefault("else_body", [])
        call["args"] = [str(arg) for arg in call["args"]]

    # 🔧 Normalize calls
    for call in normalized["calls"]:
        call.setdefault("name", "")
        call.setdefault("args", [])

    state["ir"] = normalized

    return state