from app.state import GraphState
from agents.parser import parse_code


def validate_code(state: GraphState) -> GraphState:
    """
    Validates generated code without execution
    """

    generated_code = state.get("generated_code", "")
    target_lang = state.get("target_language", "")
    original_ir = state.get("ir", [])

    validation = {
        "syntax_valid": False,
        "ir_match": False,
        "errors": None
    }

    try:
        # 🔹 Step 1: Syntax validation
        temp_state = {
            "source_code": generated_code,
            "source_language": target_lang
        }

        parse_code(temp_state)
        validation["syntax_valid"] = True

        # 🔹 Step 2: Semantic validation (NO IR roundtrip)
        generated_code_lower = generated_code.lower()

        # Loop detection
        loop_present = "for" in generated_code_lower or "while" in generated_code_lower

        # Print detection
        print_keywords = ["print", "println", "printf"]
        print_present = any(k in generated_code_lower for k in print_keywords)

        # Check original logic intent
        has_loop_in_ir = any(node.get("type") == "loop" for node in original_ir)

        if has_loop_in_ir and loop_present and print_present:
            validation["ir_match"] = True

    except Exception as e:
        validation["errors"] = str(e)

    return {"validation_result": validation}