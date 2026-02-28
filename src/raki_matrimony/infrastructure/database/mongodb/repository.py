""" Repository for connecting to database"""

from ....domain.identity_schemas import IdentityCreate, IdentityUpdate

class IdentityRepository:
    def __init__(self, db):
        self._collection = db["identity_collection"]

    async def insert_one(self, data: IdentityCreate):
        result = await self._collection.insert_one(data)
        return result.inserted_id
    
    async def insert_many(self, data: list[IdentityCreate]):
        result = await self._collection.insert_many(data)
        return result.acknowledged
        
    
    async def update_one(self, id: str,  data: IdentityUpdate):
        query_filter = { "_id": id }
        update_operation = { "$set": data }
        result = await self._collection.find_one_and_update(query_filter, update_operation)
        return result.modified_count

    async def update_many(self):
        pass




    async def delete_one(self):
        pass

    async def delete_many(self):
        pass

    async def find_one(self):
        pass

    async def find_many(self):
        pass

    async def find_count(self):
        pass

    async def find_unique(self):
        pass
