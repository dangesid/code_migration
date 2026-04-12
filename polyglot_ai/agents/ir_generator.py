from app.state import GraphState
from ir.schema import (
    create_loop_ir,
    create_while_ir,
    create_if_ir,
    create_assignment_ir,
    create_function_call_ir,
)


def generate_ir(state: GraphState) -> dict:
    """
    Universal IR generator from AST
    """

    ast = state.get("ast", {})

    ir = []

    def traverse(node):
        node_type = node.get("type", "")
        text = node.get("text", "")

        # 🔁 FOR LOOP (generic detection)
        if "for" in node_type:
            iterator = None
            loop_end = None

            for child in node.get("children", []):
                if child.get("type") == "identifier" and not iterator:
                    iterator = child.get("text")

                if "integer" in child.get("type", ""):
                    try:
                        loop_end = int(child.get("text"))
                    except:
                        pass

            body = []

            # detect function calls inside loop
            for child in node.get("children", []):
                if child.get("type") == "call":
                    func_name = child.get("children", [{}])[0].get("text", "func")
                    args = []

                    for arg_node in child.get("children", []):
                        if arg_node.get("type") == "argument_list":
                            for sub in arg_node.get("children", []):
                                if sub.get("type") == "identifier":
                                    args.append(sub.get("text"))

                    body.append(create_function_call_ir(func_name, args))

            ir.append(create_loop_ir(iterator or "i", 0, loop_end or 0, body))

        # 🔁 WHILE LOOP
        elif "while" in node_type:
            ir.append(create_while_ir(text, []))

        # 🔁 FUNCTION CALL
        elif node_type == "call":
            func_name = node.get("children", [{}])[0].get("text", "func")
            args = []

            for arg_node in node.get("children", []):
                if arg_node.get("type") == "argument_list":
                    for sub in arg_node.get("children", []):
                        
                        # ✅ identifiers
                        if sub.get("type") == "identifier":
                            args.append(sub.get("text"))

                        # ✅ strings (FIX 🔥)
                        elif sub.get("type") == "string":
                            args.append(sub.get("text").strip('"'))

            ir.append(create_function_call_ir(func_name, args))
        # 🔁 ASSIGNMENT (basic)
        elif "assignment" in node_type:
            parts = text.split("=")
            if len(parts) == 2:
                ir.append(create_assignment_ir(parts[0].strip(), parts[1].strip()))

        # recurse
        for child in node.get("children", []):
            traverse(child)

    traverse(ast)

    return {"ir": ir}