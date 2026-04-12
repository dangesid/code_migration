from app.state import GraphState
from llm.ollama_client import generate_with_ollama
import json


def generate_code(state: GraphState) -> GraphState:
    """
    Converts mapped IR into target language code using LLM
    """

    mapped_ir = state.get("mapped_ir", [])
    target_lang = state.get("target_language")

    prompt = f"""
You are a code generator.

Convert the following IR into {target_lang} code.

Rules:
- Only return code
- No explanations
- No comments

IR:
{json.dumps(mapped_ir, indent=2)}
"""

    generated_code = generate_with_ollama(prompt)

    state["generated_code"] = generated_code
    return state