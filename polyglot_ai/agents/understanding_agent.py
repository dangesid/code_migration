import json
from app.state import GraphState
from llm.ollama_client import generate_with_ollama


def extract_json(text: str):
    """
    Extract JSON safely from LLM response
    """
    try:
        start = text.index("{")
        end = text.rindex("}") + 1
        return json.loads(text[start:end])
    except Exception:
        return {"functions": [], "loops": [], "conditions": [], "calls": []}


def understanding_agent(state: GraphState) -> GraphState:
    """
    Converts ANY language → Universal IR using LLM
    """

    code = state.get("anonymized_code") or state.get("source_code")
    source_lang = state.get("source_language", "")

    prompt = f"""
You are a compiler front-end.

Convert the following {source_lang} code into a UNIVERSAL INTERMEDIATE REPRESENTATION (IR).

STRICT RULES:
- Output ONLY valid JSON
- No explanation
- No markdown
- Capture logic, NOT syntax
- Preserve:
  - functions
  - loops
  - conditions
  - variables
  - function calls

IR FORMAT:
{{
  "functions": [],
  "loops": [],
  "conditions": [],
  "calls": [
    {{
      "name": "",
      "args": ["EXACT VALUES HERE"]
    }}
  ]
}}

Think step-by-step internally before generating output.

CODE:
{code}
"""

    response = generate_with_ollama(prompt)

    ir = extract_json(response)

    state["ir"] = ir

    return state