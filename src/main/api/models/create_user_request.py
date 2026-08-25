from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel
from typing import Annotated
from src.main.api.enums.user_role import UserRoles

class CreateUserRequest(BaseModel):
    username: Annotated[str, CreationRule(regex=r'^[A-Za-z0-9]{3,15}$')]
    password: Annotated[str, CreationRule(regex=r'^[A-Z]{3}[a-z]{1}[0-9]{2}[!$_]{4}$')]
    role: str = UserRoles.USER.value