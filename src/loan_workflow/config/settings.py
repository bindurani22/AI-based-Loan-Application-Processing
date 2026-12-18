from pydantic_settings import BaseSettings, SettingsConfigDict  

class Settings(BaseSettings):
    app_name: str = "Loan Application Agentic Workflow"
    # app_version: str = "1.0.0"

    database_host: str = "postgres"
    database_port: int = 5432
    database_name: str = "loan_workflow"
    database_user: str = "loan_user"
    database_password: str = "loan_dev"

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama2:latest"
    ollama_temperature: float = 0.0
    ollama_max_tokens: int = 2048

    mock_service_base_url: str = "http://localhost:8001"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()
    
