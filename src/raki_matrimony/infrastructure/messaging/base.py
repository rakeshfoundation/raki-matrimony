"""Abstract base class for all messaging"""

from abc import ABC

class EventBaseClass(ABC):

    """
    Created Abstract baseclass as a contract, in future if we are going to implement multiple brokers then this makes sense.
    as of now we only have one broker(rabbitmq)
    """

    def connect(self) -> None:
        pass

    def disconnect()-> None:
        pass

    def publish() -> str:
        pass

    def healthcheck() -> dict:
        pass