from app.state import GraphState
from parsers.tree_sitter_setup import get_tree_sitter_parser
from app.config import is_supported_language


def parse_code(state: GraphState) -> dict:
    """
    Parses code into AST (supported languages)
    OR switches to fallback mode (unsupported languages)
    """

    code = state.get("source_code")
    language = state.get("source_language", "").lower()

    # 🔥 STEP 1: Check if language is supported
    if not is_supported_language(language):
        print(f"⚠️ {language} is NOT supported → using LLM fallback mode")

        return {
            "ast": None,
            "parse_mode": "fallback"
        }

    # 🔥 STEP 2: Try AST parsing
    try:
        parser = get_tree_sitter_parser(language)

        tree = parser.parse(bytes(code, "utf8"))

        def node_to_dict(node):
            return {
                "type": node.type,
                "text": node.text.decode("utf-8"),
                "children": [node_to_dict(child) for child in node.children],
            }

        ast_dict = node_to_dict(tree.root_node)

        print(f"✅ AST parsing successful for: {language}")

        return {
            "ast": ast_dict,
            "parse_mode": "ast"
        }

    # 🔥 STEP 3: Fallback if parser fails
    except Exception as e:
        print(f"⚠️ Parser failed for {language} → switching to fallback mode")
        print(f"Error: {e}")

        return {
            "ast": None,
            "parse_mode": "fallback"
        }