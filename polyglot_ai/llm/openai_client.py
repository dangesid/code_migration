from openai import OpenAI
from app.config import settings
from tenacity import retry, stop_after_attempt, wait_exponential

client = OpenAI(api_key=settings.OPENAI_API_KEY)

@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1,max=5))
def generate_with_openai(prompt: str) -> str:
    """
    Generate response using OPENAI with retry mechanism
    """
    response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {"role": "system","content": "You are an expert code translator to any other programming language"},
        {"role": "user","content": prompt}       
        ],
        temperature=settings.TEMPERATURE,
        max_tokens=settings.MAX_TOKENS
    )
    return response.choices[0].message.content.strip()
