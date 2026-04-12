from tree_sitter_languages import get_language, get_parser

LANGUAGE_MAP = {
    "python": "python",
    "java": "java",
    "c": "c",
    "cpp":"cpp",
    "javascript": "javascript",
}
def get_tree_sitter_parser(language: str):
    """
    Returns a tree-sitter parser for given langauge
    """

    if language not in LANGUAGE_MAP:
        supported = ", ".join(LANGUAGE_MAP.keys())
        raise ValueError(
            f"Unsupported language: '{language}'. Supported languages: {supported}"
    )
    # lang = get_language(LANGUAGE_MAP[language])
    parser = get_parser(LANGUAGE_MAP[language])

    return parser