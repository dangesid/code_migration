from typing import Dict, Any, List


def create_loop_ir(iterator: str, start: int, end: int, body: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "type": "loop",
        "loop_type": "for",
        "iterator": iterator,
        "range": [start, end],
        "body": body,
    }


def create_while_ir(condition: str, body: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "type": "loop",
        "loop_type": "while",
        "condition": condition,
        "body": body,
    }


def create_if_ir(condition: str, body: List[Dict[str, Any]]) -> Dict[str, Any]:
    return {
        "type": "conditional",
        "condition": condition,
        "body": body,
    }


def create_assignment_ir(variable: str, value: str) -> Dict[str, Any]:
    return {
        "type": "assignment",
        "variable": variable,
        "value": value,
    }


def create_function_call_ir(name: str, args: List[str]) -> Dict[str, Any]:
    return {
        "type": "function_call",
        "name": name,
        "args": args,
    }