from app.state import GraphState
from llm.ollama_client import generate_with_ollama
import json


def validate_code(state: GraphState) -> GraphState:
    generated_code = state.get("generated_code", "") or ""
    ir = state.get("ir", {}) or {}
    target_lang = state.get("target_language", "")

    validation = {
        "syntax_valid": True,
        "ir_match": False,
        "confidence": 0.0,
        "errors": []
    }

    try:
        # Detect what actually exists in IR
        has_loops = len(ir.get("loops", [])) > 0
        has_conditions = len(ir.get("conditions", [])) > 0
        has_calls = len(ir.get("calls", [])) > 0

        # Dynamic validation rules
        rules = []
        if has_loops:
            rules.append("loops correctness (bounds, iteration)")
        if has_conditions:
            rules.append("conditions correctness")
        if has_calls:
            rules.append("function calls correctness")

        rules_text = "\n- ".join(rules) if rules else "basic correctness"

        prompt = f"""
You are a strict code reviewer.

Validate ONLY what exists in the IR.

STRICT RULES:
- Do NOT assume missing constructs
- ONLY validate features present in IR
- Be strict but fair

Check:
- {rules_text}
- literal values must match EXACTLY

Return ONLY JSON:

{{
  "ir_match": true/false,
  "confidence": 0.0 to 1.0,
  "errors": ["list of issues"]
}}

IR:
{ir}

CODE:
{generated_code}
"""

        response = generate_with_ollama(prompt)

        # Safe JSON parsing
        try:
            start = response.index("{")
            end = response.rindex("}") + 1
            result = json.loads(response[start:end])
        except:
            result = {
                "ir_match": False,
                "confidence": 0.3,
                "errors": ["Invalid validation response"]
            }

        validation.update(result)

        # HARD CHECK — literal preservation
        def extract_literals(ir_data):
            literals = []
            for call in ir_data.get("calls", []):
                for arg in call.get("args", []):
                    if isinstance(arg, str):
                        literals.append(arg.lower())
            return literals

        literals = extract_literals(ir)
        code_lower = generated_code.lower()

        for literal in literals:
            if literal and literal not in code_lower:
                validation["ir_match"] = False
                validation["confidence"] = min(validation["confidence"], 0.3)
                validation["errors"].append(f"Missing literal value: {literal}")

        # Final cleanup
        if not validation["errors"]:
            validation["errors"] = []

    except Exception as e:
        validation["errors"] = [str(e)]
        validation["ir_match"] = False
        validation["confidence"] = 0.0

    state["validation_result"] = validation
    state["needs_correction"] = not validation.get("ir_match", False)

    return state