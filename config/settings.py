from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # LLM
    openai_api_key: str = ""
    llm_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"

    # Paths
    chroma_db_path: str = "./data/chroma_db"
    code_files_path: str = "./data/code_files"

    # App
    app_name: str = "AI Code Generator"
    debug: bool = False

    class Config:
        env_file = ".env"


settings = Settings()
