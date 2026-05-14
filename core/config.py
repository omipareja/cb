from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """ Application settings. """
    REDIS_HOST: str
    REDIS_PORT: int
    FAILURE_WINDOW: int
    FAILURE_THRESHOLD: int = 5
    RECOVERY_TIMEOUT: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
