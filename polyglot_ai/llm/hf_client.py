import requests
from app.config import settings


API_URL = f"https://router.huggingface.co/hf-inference/models/{settings.HF_MODEL}"
headers = {"Authorization": f"Bearer {settings.HF_TOKEN}"}


def generate_with_hf(prompt: str) -> str:
    """
    Fallback LLM using HuggingFace Inference API
    """

    payload = {
        "inputs": prompt,
        "parameters": {
            "temperature": settings.TEMPERATURE,
            "max_new_tokens": settings.MAX_TOKENS
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        raise Exception(f"HF API Error: {response.text}")
    result = response.json()
    if isinstance(result, list):
        return result[0].get("generated_text", "")
    elif isinstance(result, dict):
        return result.get("generated_text", "")
    else:
        return str(result)