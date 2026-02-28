"""Mongodb database manager"""


from pymongo import AsyncMongoClient
import logging

class MongodbManager:

    def __init__(self, settings):
        self._settings = settings
        self._client = None
        self._database = None

    async def connect(self) -> None:
        self._client = AsyncMongoClient(
            self._settings.connection_url
        )
        self._database = self._client[self._settings.database_name]
        await self._client.admin.command("ping")
        logging.info("Mongodb connected successfully")

    async def disconnect(self) -> None:
        if self._client:
            await self._client.close()
            self._client = None
            self._database = None


    def get_database(self):
        if self._database:
            return self._database
        
    @staticmethod
    def create_index(collection: str) -> None:

        self._database.create_index("user_name", unique=True)
        
    
