from app.state import GraphState


def map_semantics(state: GraphState) -> GraphState:
    """
    Adapts IR based on target language semantics
    """

    ir = state.get("ir", [])
    target_lang = state.get("target_language")

    mapped_ir = []

    for node in ir:
        if node["type"] == "loop":
            mapped_node = node.copy()

            # Language-specific adaptations
            if target_lang == "java":
                mapped_node["init"] = f"int {node['iterator']} = {node['range'][0]}"
                mapped_node["condition"] = f"{node['iterator']} < {node['range'][1]}"
                mapped_node["increment"] = f"{node['iterator']}++"

            elif target_lang == "python":
                # Already Python style
                pass

            mapped_ir.append(mapped_node)

        else:
            mapped_ir.append(node)

    state["mapped_ir"] = mapped_ir
    return state