from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Ceros AI"
    DATABASE_URL: str = "sqlite:///./ceros_ai.db"
    SECRET_KEY: str = "supersecretkey"  # à changer en production
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"    

settings = Settings()
