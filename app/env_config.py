from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_hostname: str
    database_name: str
    database_username: str
    database_password: str
    database_port: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    
    # method to import environment variable values to respective properties above
    class Config:
        env_file = '.env'
    
settings = Settings()