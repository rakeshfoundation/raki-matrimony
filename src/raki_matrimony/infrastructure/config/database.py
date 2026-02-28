from pydantic_settings import BaseSettings, SettingsConfigDict

class MongodbSettings(BaseSettings):
    """
    Values for MongoDB will be read by .env file
    """

    model_config = SettingsConfigDict(
        env_prefix="MONGODB_",
        env_file=".env",
        case_sensitive=False,
        extra="ignore"
    )

    host: str
    port: int
    username: str
    password: str
    auth_source: str
    database_name: str

    @property
    def connection_url(self) -> str:
        return f"mongodb://{self.username}:{self.password}@{self.host}:{self.port}/?authSource={self.auth_source}"
    

    @property
    def connection_masked_url(self) -> str:
        return(
            f"mongodb://{self.username}:****"
            f"@{self.host}:{self.port}"
            f"/?authSource={self.auth_source}"
        )
