from app.state import GraphState
from ir.schema import create_loop_ir, create_print_ir


def generate_ir(state: GraphState) -> GraphState:
    """
    Converts AST + context into Intermediate Representation (IR)
    """

    context = state.get("context", {})
    ast = state.get("ast", {})

    ir = []

    # 🔹 Very basic MVP logic (we will expand later)

    if context.get("has_loops"):
        iterator = None
        loop_end = 0

        # Extract iterator + range from AST (simplified)
        def find_loop_info(node):
            nonlocal iterator, loop_end

            if node["type"] == "identifier" and not iterator:
                iterator = node["text"]

            if "integer" in node["type"]:
                try:
                    loop_end = int(node["text"])
                except:
                    pass

            for child in node.get("children", []):
                find_loop_info(child)

        find_loop_info(ast)

        # Detect print inside loop
        body = []

        for func in context.get("function_calls", []):
            if "print" in func:
                body.append(create_print_ir(iterator))

        ir.append(create_loop_ir(iterator or "i", 0, loop_end, body))

    state["ir"] = ir
    return state