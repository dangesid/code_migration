from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    """
    Central configuration for the system
    """

    # 🔹 Model Config
    MODEL_PROVIDER: str = os.getenv("MODEL_PROVIDER", "ollama")  # default local
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    HF_TOKEN: str = os.getenv("HF_TOKEN", "")
    HF_MODEL: str = os.getenv("HF_MODEL", "")

    TEMPERATURE: float = float(os.getenv("TEMPERATURE", 0.2))
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", 2000))

    # Supported Languages (AST Mode)
    SUPPORTED_LANGUAGES = [
        "python",
        "java",
        "c",
        "cpp",
        "javascript"
    ]

    # 🔥 Fallback Languages (LLM Mode)
    # (Informational — everything not in supported goes here)
    FALLBACK_NOTE = "All other languages use LLM fallback (scala, rust, go, etc.)"


settings = Settings()


# 🔹 Helper Functions

def is_supported_language(lang: str) -> bool:
    """
    Check if language is supported via AST
    """
    return lang.lower() in settings.SUPPORTED_LANGUAGES


def get_execution_mode(lang: str) -> str:
    """
    Returns mode: 'ast' or 'fallback'
    """
    return "ast" if is_supported_language(lang) else "fallback"