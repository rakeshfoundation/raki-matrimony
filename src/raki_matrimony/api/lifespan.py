from fastapi import FastAPI
from contextlib import asynccontextmanager
from ..infrastructure.database.mongodb.manager import MongodbManager
from ..infrastructure.config.database import MongodbSettings

mongodb_settings_instance = MongodbSettings()
mongodb_manager_instance = MongodbManager(settings=mongodb_settings_instance)

import logging
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await mongodb_manager_instance.connect()
    yield
    await mongodb_manager_instance.disconnect()