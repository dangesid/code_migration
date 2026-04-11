from typing import TypedDict, Optional, Dict, Any 

class GraphState(TypedDict, total=False):

    """
    Shared state across all agents in langGraph Pipeline
    """

    #input 
    source_code : str
    source_language: str
    target_language: str

    #Security
    anonymized_code: Optional[str]

    #Parsing
    ast: Optional[Dict[str, Any]]

    # Context Understanding
    context: Optional[Dict[str, Any]]

    #Intermidiate Representation (CORE)
    ir: Optional[Dict[str, Any]]

    #Semantic Mapping
    mapped_ir: Optional[Dict[str, Any]]

    #output
    generated_code: Optional[str]

    #Validation
    validated_result: Optional[Dict[str, Any]]

    # Metadata
    errors: Optional[str]

    