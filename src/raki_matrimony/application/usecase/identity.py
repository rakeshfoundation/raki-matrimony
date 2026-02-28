"""Identity usecase"""

from ...infrastructure.database.mongodb.repository import IdentityRepository
from ...domain.identity_schemas import IdentityCreateResponse, IdentityCreate
from ...domain.identity_model import IdentityModel

class IdentityCreateUsecase:
    def __init__(
            self, 
            repository: IdentityRepository, 
            event
    ):
        self._repository = repository
        self._event = event

    async def execute(self, identity_create: IdentityCreate) -> IdentityCreateResponse:

        if await self._repository.find_one({"user_id": identity_create.user_id}):
            raise ValueError(f"Record {identity_create.user_id} already exists")
        
        identity = IdentityModel(
            user_id = identity_create.user_id,
            user_name = identity_create.user_name,
            user_first_name = identity_create.user_first_name,
            user_last_name = identity_create.user_last_name,
            user_email = identity_create.user_email,
        )

        create_identity = await self._repository.insert_one(identity)

        # await self._publish_event(identity_create)
        # await self._create_authorization_tuples(identity_create)

        return create_identity
    
    async def _publish_event(self, identity_create):
        pass

    async def _create_authorization_tuples(self, identity_create):
        pass