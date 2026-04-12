from app.state import GraphState
from parsers.tree_sitter_setup import get_tree_sitter_parser

def parse_code(state: GraphState) -> GraphState:
    """
    Convert code into AST using tree-sitter
    """

    code = state.get("anonymized_code") or state.get("source_code")
    language= state.get("source_language")
    if not isinstance(language, str):
        raise ValueError(f"Invalid language type: {language}")

    language = language.lower().strip()

    parser = get_tree_sitter_parser(language)
    tree = parser.parse(bytes(code, "utf-8"))
    print("Parser received language:", language)

    # Convert AST to readable structure
    def node_to_dict(node):
        return {
            "type": node.type,
            "text": node.text.decode("utf-8"),
            "children": [node_to_dict(child) for child in node.children],
        }

    ast_dict = node_to_dict(tree.root_node)

    state["ast"] = ast_dict
    return state