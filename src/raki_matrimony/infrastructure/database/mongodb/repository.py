""" Repository for connecting to database"""

from ....domain.identity_schemas import IdentityCreate, IdentityUpdate

class IdentityRepository:
    def __init__(self, db):
        self._collection = db["identity_collection"]

    async def create(self, data: IdentityCreate):
        result = await self._collection.insert_one(data)
        return result.inserted_id
    
    async def update(self, id: str,  data: IdentityUpdate):
        result = await self._collection.find_one_and_update
