from app.state import GraphState
from llm.ollama_client import generate_with_ollama
import json


def clean_code(code: str) -> str:
    """
    Remove markdown if present
    """
    if not code:
        return ""

    code = code.strip()

    if code.startswith("```"):
        lines = code.split("\n")
        return "\n".join(lines[1:-1]).strip()

    return code


def generate_code(state: GraphState) -> GraphState:
    """
    Generate code from IR or fallback to direct translation
    """

    ir = state.get("ir")
    source_code = state.get("source_code")
    source_lang = state.get("source_language")
    target_lang = state.get("target_language")

    # 🔥 =========================
    # 🟢 IR-BASED GENERATION
    # 🔥 =========================
    if ir and any(ir.values()):
        print("🧠 Using IR-based generation")

        prompt = f"""
You are a compiler backend.

Convert the following INTERMEDIATE REPRESENTATION (IR)
into a complete {target_lang} program.

STRICT RULES:
- Output ONLY code
- No explanation
- No markdown
- Must be COMPLETE and executable
- Preserve logic exactly
- Include entry point (main function) if required

IR:
{json.dumps(ir, indent=2)}
"""

        code = generate_with_ollama(prompt)
        code = clean_code(code)

        state["generated_code"] = code
        return state

    # 🔥 =========================
    # 🔴 FULL FALLBACK (ANY LANGUAGE)
    # 🔥 =========================
    print("🚀 Using FULL LLM fallback")

    prompt = f"""
You are a compiler backend.

Convert the following INTERMEDIATE REPRESENTATION (IR)
into a correct {target_lang} program.

CRITICAL RULES:
- Output ONLY code
- No explanation
- No markdown
- Must be COMPLETE and executable
- Preserve logic EXACTLY

LOOP RULES:
- If "inclusive": false → use < end
- If "inclusive": true → use <= end

FUNCTION RULES:
- DO NOT create helper functions like print()
- Use native language functions only:
  - Java → System.out.println
  - Python → print
  - C → printf
  - JavaScript → console.log

DATA RULE:
- Use arguments EXACTLY from IR
- NEVER modify string values
- NEVER replace values (like "hello" → 'a')

IMPORTANT:
- Do NOT change loop bounds
- Do NOT add extra iterations
- Do NOT invent logic

IR:
{json.dumps(ir, indent=2)}
"""

    code = generate_with_ollama(prompt)
    code = clean_code(code)

    state["generated_code"] = code
    return state