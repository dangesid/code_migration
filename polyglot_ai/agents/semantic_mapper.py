from app.state import GraphState


def map_semantics(state: GraphState) -> dict:
    """
    Converts IR into language-specific mapped IR
    """

    ir = state.get("ir", [])
    target_lang = state.get("target_language", "").lower()

    mapped_ir = []

    for node in ir:

        # 🔁 LOOP HANDLING
        if node["type"] == "loop" and node.get("loop_type") == "for":

            iterator = node.get("iterator", "i")
            start, end = node.get("range", [0, 0])

            mapped_node = node.copy()

            if target_lang == "java":
                mapped_node["init"] = f"int {iterator} = {start}"
                mapped_node["condition"] = f"{iterator} < {end}"
                mapped_node["increment"] = f"{iterator}++"

            elif target_lang == "c":
                mapped_node["init"] = f"int {iterator} = {start}"
                mapped_node["condition"] = f"{iterator} < {end}"
                mapped_node["increment"] = f"{iterator}++"

            elif target_lang == "javascript":
                mapped_node["init"] = f"let {iterator} = {start}"
                mapped_node["condition"] = f"{iterator} < {end}"
                mapped_node["increment"] = f"{iterator}++"

            elif target_lang == "python":
                mapped_node["python_range"] = f"range({start}, {end})"

            mapped_ir.append(mapped_node)

        # 🔁 FUNCTION CALL HANDLING
        elif node["type"] == "function_call":

            mapped_node = node.copy()

            func_name = node.get("name")

            # normalize print
            if func_name in ["print", "println"]:
                if target_lang == "java":
                    mapped_node["name"] = "System.out.println"
                elif target_lang == "c":
                    mapped_node["name"] = "printf"
                elif target_lang == "javascript":
                    mapped_node["name"] = "console.log"
                elif target_lang == "python":
                    mapped_node["name"] = "print"

            mapped_ir.append(mapped_node)

        # 🔁 DEFAULT PASS
        else:
            mapped_ir.append(node)

    return {"mapped_ir": mapped_ir}