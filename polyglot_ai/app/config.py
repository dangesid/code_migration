from dotenv import load_dotenv
import os 

load_dotenv()

class Settings:

    MODEL_PROVIDER: str = os.getenv("MODEL_PROVIDER","openai")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY","")
    OPENAI_MODEL : str = os.getenv("OPENAI_MODEL", "gpt-40-mini")

    HF_TOKEN: str = os.getenv("HF_TOKEN","")
    HF_MODEL: str = os.getenv("HF_MOEL","")

    TEMPERATURE: float = float(os.getenv("TEMPERATURE",0.2))
    MAX_TOKENS: int = int(os.getenv("MAX_TOKEN",2000))


settings = Settings()
