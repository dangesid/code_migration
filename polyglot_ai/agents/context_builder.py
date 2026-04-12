from app.state import GraphState

def build_context(state: GraphState) -> GraphState:
    """
    Extracts semantic context from AST
    """

    ast = state.get("ast")

    context = {
        "has_loops": False,
        "loop_types": [],
        "variables": set(),
        "function_calls": set(),
    }

    def traverse(node):
        node_type = node.get("type", "")
        text = node.get("text", "")

        # Detect loops
        if "for" in node_type:
            context["has_loops"] = True
            context["loop_types"].append("for")

        if "while" in node_type:
            context["has_loops"] = True
            context["loop_types"].append("while")

        # Detect function calls (basic heuristic)
        if node_type == "call":
            context["function_calls"].add(text)

        # Detect identifiers (variables)
        if node_type == "identifier":
            context["variables"].add(text)

        for child in node.get("children", []):
            traverse(child)

    traverse(ast)

    # Convert sets to lists
    context["variables"] = list(context["variables"])
    context["function_calls"] = list(context["function_calls"])

    state["context"] = context
    return state