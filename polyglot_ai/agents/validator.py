from app.state import GraphState
from agents.parser import parse_code


def validate_code(state: GraphState) -> dict:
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
        # 🔹 Step 1: Syntax validation using parser
        temp_state = {
            "source_code": generated_code,
            "source_language": target_lang
        }

        parse_code(temp_state)
        validation["syntax_valid"] = True

        # 🔹 Step 2: Semantic validation (universal)
        generated_code_lower = generated_code.lower()

        # Detect loops in generated code
        loop_present = "for" in generated_code_lower or "while" in generated_code_lower

        # Detect print/function output
        print_keywords = ["print", "println", "printf", "console.log"]
        print_present = any(k in generated_code_lower for k in print_keywords)

        # Detect intent from IR
        has_loop = any(node.get("type") == "loop" for node in original_ir)
        has_function_call = any(node.get("type") == "function_call" for node in original_ir)

        # ✅ Flexible semantic validation
        if (has_loop and loop_present) or (has_function_call and print_present):
            validation["ir_match"] = True

    except Exception as e:
        validation["errors"] = str(e)

    return {"validation_result": validation}