from tree_sitter import Parser, Language

# Import language bindings
import tree_sitter_python
import tree_sitter_javascript
import tree_sitter_c
import tree_sitter_cpp
import tree_sitter_java


def load_language(lang_module):
    """
    Converts PyCapsule → Language object
    """
    return Language(lang_module.language())


LANGUAGE_MAP = {
    "python": load_language(tree_sitter_python),
    "javascript": load_language(tree_sitter_javascript),
    "c": load_language(tree_sitter_c),
    "cpp": load_language(tree_sitter_cpp),
    "java": load_language(tree_sitter_java),
}


def get_tree_sitter_parser(language: str):
    language = language.lower()

    if language not in LANGUAGE_MAP:
        supported = ", ".join(LANGUAGE_MAP.keys())
        raise ValueError(
            f"Unsupported language: '{language}'. Supported languages: {supported}"
        )

    parser = Parser()

    # ✅ Now correct type
    parser.language = LANGUAGE_MAP[language]

    return parser