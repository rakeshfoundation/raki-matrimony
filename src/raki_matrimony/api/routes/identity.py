from fastapi import APIRouter, status
from ...domain.identity_schemas import IdentityCreateResponse, IdentityCreate
from ...application.usecase.identity import IdentityCreateUsecase

router = APIRouter(
    prefix="/identity",
    tags=["Identity"]
)


@router.post("", response_model=IdentityCreateResponse, status_code=status.HTTP_201_CREATED, summary="Create new identity")
async def create_identity(
    data: IdentityCreate
    repository: IdentityRepository
    ):
    
    identity = await IdentityCreateUsecase.execute(identity_create=data)
    return IdentityCreateResponse(**identity.model_dump())
