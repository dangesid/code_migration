from typing import TypedDict, List, Dict, Any


class GraphState(TypedDict, total=False):
    source_code: str
    source_language: str
    target_language: str

    ast: Dict[str, Any]
    context: Dict[str, Any]
    ir: List[Dict[str, Any]]
    mapped_ir: List[Dict[str, Any]]

    generated_code: str
    validation_result: Dict[str, Any]