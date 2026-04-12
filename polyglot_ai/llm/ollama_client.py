import ollama


def generate_with_ollama(prompt: str) -> str:
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a strict code generator.\n"
                    "ONLY return valid code.\n"
                    "NO explanations.\n"
                    "NO markdown.\n"
                    "NO extra text.\n"
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()