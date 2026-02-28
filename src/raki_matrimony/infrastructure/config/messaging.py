"""Messaging queue settings"""

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal, Optional

class Rabbitmqsettings(BaseSettings):
    """
    Values for Rabbitmq will be read by .env file
    """

    model_config = SettingsConfigDict(
        env_prefix="RABBITMQ_",
        env_file=".env",
        case_sensitive=False,
        extra="ignore"
    )

    # url will contains connection string amqp://guest:guest@localhost:5672/
    url: Optional[str]
    host: Optional[str]
    port: int = 5672
    username: Optional[str]
    password: Optional[str]
    exchange_name: str
    exchange_type: Literal["direct", "topic", "fanout", "headers"]
    queue_durable: bool = True
    message_persistent: bool = True

    @property
    @computed_field
    def connection_url(self):
        if not self.url:
            return f"amqp://{self.username}:{self.password}@{self.host}:{self.port}/"
        else:
            return self.url

