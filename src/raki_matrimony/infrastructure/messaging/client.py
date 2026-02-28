"""Rabbitmq Client connection"""

from .base import EventBaseClass
from ..config.messaging import Rabbitmqsettings
import logging
from uuid import uuid4
import aio_pika

from aio_pika import Channel, Connection, Exchange, DeliveryMode, Message

logger = logging.getLogger(__name__)

class EventClient(EventBaseClass):

    def __init__(self, settings:Rabbitmqsettings):
        self.settings = settings
        self._connection: Connection = None
        self._exchange: Exchange = None
        self._channel: Channel = None
    
    async def connect(self) -> None:

        if self._connection:
            logger.info("Already connected to rabbitmq")
        self._connection = await aio_pika.connect_robust(self.settings.connection_url, ssl=False)

        self._channel = await self._connection.channel()

        self._exchange = await self._channel.declare_exchange(
            self.settings.exchange_name,
            type=self.settings.exchange_type,
            durable=self.settings.queue_durable
        )

    async def disconnect(self)-> None:

        await self._connection.close()
        self._connection = None
        self._exchange = None
        self._channel = None

    async def publish(self, * , payload, routing_key ) -> str:
        
        event_id = str(uuid4())
        delivery_mode = self.settings.message_persistent
        custom_payload = {
            "event_id": event_id,
            "payload": payload
        }
        message = Message(
            body=custom_payload,
            delivery_mode=delivery_mode
        )
        
        self._exchange.publish(message=message, routing_key=routing_key)

        return 

    async def healthcheck() -> dict:
        pass