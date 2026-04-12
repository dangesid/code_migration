from app.state import GraphState
from llm.ollama_client import generate_with_ollama
import json


def generate_code(state: GraphState) -> dict:
    """
    Converts mapped IR into target language code using LLM
    """

    mapped_ir = state.get("mapped_ir", [])
    target_lang = state.get("target_language", "").lower()

    prompt = f"""
You are a code generator.

Convert the following IR into simple {target_lang} code.

IMPORTANT RULES:
- DO NOT recreate IR
- DO NOT create arrays or objects
- DO NOT explain anything
- DO NOT wrap in functions unless needed
- ONLY produce equivalent executable code

Examples:
IR:
{{"type": "function_call", "name": "print", "args": ["hello"]}}

Output (python):
print("hello")

Output (javascript):
console.log("hello")

Now convert:

IR:
{json.dumps(mapped_ir, indent=2)}
"""

    generated_code = generate_with_ollama(prompt)

    return {"generated_code": generated_code}