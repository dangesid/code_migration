from typing import Dict, Any


def create_loop_ir(iterator: str, start: int, end: int, body: list) -> Dict[str, Any]:
    return {
        "type": "loop",
        "loop_type": "for",
        "iterator": iterator,
        "range": [start, end],
        "body": body,
    }


def create_print_ir(value: str) -> Dict[str, Any]:
    return {
        "type": "print",
        "value": value,
    }