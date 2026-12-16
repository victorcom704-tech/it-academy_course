from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str = "https://restful-booker.herokuapp.com/"
    admin_username: str = "admin"
    admin_password: str = "password123"
    timeout: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
