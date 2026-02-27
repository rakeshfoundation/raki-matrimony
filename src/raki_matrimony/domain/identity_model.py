"""Identity model which covers all users details"""
from pydantic import BaseModel, ConfigDict, Field, EmailStr, computed_field
from enum import Enum
from datetime import datetime


class UserType(str, Enum):
    """
    User clasification
    """
    REGULAR = "regular"
    ADMIN = "admin"

class UserStatus(str, Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"

class Identity(BaseModel):
    """
    Users additional details
    """
    user_id: str
    user_name: str
    user_first_name: str
    user_last_name: str
    user_full_name: str
    user_email: EmailStr
    user_type: UserType = UserType.REGULAR
    created_at: datetime = datetime.datetime.now(datetime.UTC)
    updated_at: datetime = datetime.datetime.now(datetime.UTC)
    last_login_time: datetime

    status: UserStatus = UserStatus.ACTIVE

    model_config = ConfigDict(
        extra="forbid",
    )

    @computed_field
    @property
    def user_full_name(self) -> str:
        return self.user_first_name + self.user_last_name
    


