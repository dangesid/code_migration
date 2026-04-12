"""
We anonymize sensitive code before sending it to the model, 
ensuring no business logic or secrets are leaked.

"""

import re
from app.state import GraphState


def anonymize_code(state: GraphState) -> GraphState:
    code = state.get("source_code", "")

    # 🔒 Step 1: Remove API keys FIRST
    code = re.sub(r'sk-[A-Za-z0-9]+', 'REDACTED', code)

    # 🔒 Step 2: Remove emails
    code = re.sub(r'\S+@\S+', 'REDACTED_EMAIL', code)

    # 🔒 Step 3: Remove URLs
    code = re.sub(r'https?://\S+', 'REDACTED_URL', code)

    # 🔒 Step 4: Protect strings
    string_map = {}

    def replace_string(match):
        key = f"__STR_{len(string_map)}__"
        string_map[key] = match.group(0)
        return key

    code = re.sub(r'(["\'])(.*?)(\1)', replace_string, code)

    # 🔄 Step 5: Rename variables
    keywords = {"print", "for", "if", "else", "while", "return"}

    tokens = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)

    replacements = {}
    var_count = 1

    for token in tokens:
        if (
            token not in replacements
            and token not in keywords
            and not token.startswith("__STR_")
        ):
            replacements[token] = f"var_{var_count}"
            var_count += 1

    for old, new in replacements.items():
        code = re.sub(rf'\b{old}\b', new, code)

    # 🔓 Step 6: Restore strings
    for key, value in string_map.items():
        code = code.replace(key, value)

    state["anonymized_code"] = code
    return state