from pydantic_settings import BaseSettings, SettingsConfigDict  
from sqlalchemy.engine import URL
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

    @property
    def workflow_database_url(self) -> str:
        return URL.create(
            drivername="postgresql",
            username=self.database_user,
            password=self.database_password,
            host=self.database_host,
            port=self.database_port,
            database=self.database_name,
            query={"options": "-csearch_path=workflow"},
        ).render_as_string(hide_password=False)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings = Settings()
    
