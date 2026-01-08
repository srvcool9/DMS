from functools import lru_cache

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str
    env: str
    db_user: str
    db_password: str
    db_host: str
    db_port: int
    db_name: str
    ollama_url: str
    model:str

    ## Microsoft SQL Server connectivity
    # @property
    # def database_url(self):
    #     return (
    #         "mssql+aioodbc://"
    #         f"{self.db_user}:{self.db_password}"
    #         f"@{self.db_host}:{self.db_port}/{self.db_name}"
    #         "?driver=ODBC+Driver+18+for+SQL+Server"
    #     )

    ##Postgres Sql
    @property
    def async_database_url(self) -> str:
        return (
            f"postgresql+asyncpg://"
            f"{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    @property
    def sync_database_url(self) -> str:
        return (
            f"postgresql+psycopg2://"
            f"{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    class Config:
        env_file = ".env"

settings = Settings()

@lru_cache
def get_settings() -> Settings:
    return Settings()