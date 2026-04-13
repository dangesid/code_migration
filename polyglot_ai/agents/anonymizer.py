import re
from app.state import GraphState


def anonymize_code(state: GraphState) -> GraphState:
    """
    Masks sensitive data before sending to LLM
    """

    code = state.get("source_code", "")

    if not code:
        return state

    mapping = {}
    counter = 1

    # Regex Patterns to detect secrets
    patterns = [
        r'(?i)api[_-]?key\s*=\s*["\'].*?["\']',
        r'(?i)secret\s*=\s*["\'].*?["\']',
        r'(?i)token\s*=\s*["\'].*?["\']',
        r'(?i)password\s*=\s*["\'].*?["\']'
    ]

    def replace(match):
        nonlocal counter
        key = f"var_{counter}"
        counter += 1
        mapping[key] = "REDACTED"
        return f'{key}="REDACTED"'

    # Apply masking
    for pattern in patterns:
        code = re.sub(pattern, replace, code)

    state["anonymized_code"] = code
    state["anonymization_map"] = mapping

    return state