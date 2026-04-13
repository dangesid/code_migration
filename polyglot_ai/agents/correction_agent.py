from app.state import GraphState
from llm.ollama_client import generate_with_ollama


def correct_code(state: GraphState) -> GraphState:
    """
    Fixes generated code using validation feedback
    """

    if not state.get("needs_correction"):
        return state

    print("Running Correction Agent...")

    generated_code = state.get("generated_code", "")
    ir = state.get("ir", {})
    errors = state.get("validation_result", {}).get("errors", [])
    target_lang = state.get("target_language", "")

    prompt = f"""
You are a compiler optimizer.

The previously generated {target_lang} code is INCORRECT.

Fix it using the IR and error feedback.

STRICT RULES:
- Output ONLY corrected code
- No explanation
- No markdown
- Preserve IR logic exactly
- Fix all errors

ERRORS:
{errors}

IR:
{ir}

INCORRECT CODE:
{generated_code}
"""

    fixed_code = generate_with_ollama(prompt)

    # clean markdown
    if fixed_code.startswith("```"):
        lines = fixed_code.split("\n")
        fixed_code = "\n".join(lines[1:-1]).strip()

    state["generated_code"] = fixed_code
    state["iteration"] = state.get("iteration", 0) + 1

    return state