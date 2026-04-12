import ollama

def generate_with_ollama(prompt: str)-> str:
    """
    Generate response using local ollama model
    """

    response = ollama.chat(
        model="llama3.2",
        messages=[{
            "role" : "system",
            "content": "You are an expert code translator. Only return the converted code. No explanations. No comments."        },
        {
            "role": "user",
            "content": prompt
        }]
    )
    return response["message"]["content"].strip()