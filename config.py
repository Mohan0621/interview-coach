from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    
    # Model settings
    model_name: str = "phi3"
    temperature: float = 0.7
    max_tokens: int = 1000

    # Interview settings
    max_questions: int = 5
    default_difficulty: Literal["easy", "medium", "hard"] = "medium"

    # RAG settings
    chunk_size: int = 500
    chunk_overlap: int = 50
    retriever_k: int = 3

    model_config = {
    "env_file": ".env"
}

settings = Settings()