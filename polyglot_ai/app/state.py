from typing import TypedDict, Dict, Any


class GraphState(TypedDict, total=False):
    # Input
    source_code: str
    source_language: str
    target_language: str

    # Security
    anonymized_code: str

    # Understanding
    ir: Dict[str, Any]

    # Generation
    generated_code: str

    # Validation
    validation_result: Dict[str, Any]

    # Control flags
    needs_correction: bool
    iteration: int