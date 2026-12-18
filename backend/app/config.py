from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./data/deltat.db"
    jwt_secret: str
    access_token_expire_minutes: int = 60 * 24 * 7
    algorithm: str = "HS256"
    initial_user_email: str | None = None
    initial_user_password: str | None = None
    cors_origins: str = "http://localhost:5173"

    @field_validator("jwt_secret")
    @classmethod
    def check_jwt_secret(cls, value: str) -> str:
        if len(value) < 16 or value.startswith("change"):
            raise ValueError("JWT_SECRET must be a random string of at least 16 characters (e.g. `openssl rand -hex 32`)")
        return value

    class Config:
        env_file = ".env"
        hide_input_in_errors = True


settings = Settings()