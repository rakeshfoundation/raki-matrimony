"""request/response schemamodel"""

from pydantic import BaseModel, EmailStr
from .identity_model import UserType, UserStatus

class IdentityCreate(BaseModel):
    user_id: str
    user_name: str
    user_first_name: str
    user_last_name: str
    user_email: EmailStr

class IdentityUpdate(BaseModel):
    user_type: UserType.REGULAR
    status: UserStatus = UserStatus.ACTIVE

class IdentityGet(BaseModel):
    pass

class IdentityDelete(BaseModel):
    pass

class IdentityCreateResponse(BaseModel):
    pass

class IdentityUpdateResponse(BaseModel):
    pass

class IdentityListResponse(BaseModel):
    pass

class IdentityDeleteResponse(BaseModel):
    pass