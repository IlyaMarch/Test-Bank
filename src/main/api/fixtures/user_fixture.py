import pytest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.enums.user_role import UserRoles

@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    user_request.role = UserRoles.USER.value
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def credit_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    user_request.role = UserRoles.CREDIT.value
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def fabric_user_request(api_manager):
    def create_user():
        user_request = RandomModelGenerator.generate(CreateUserRequest)
        user_request.role = UserRoles.USER.value
        api_manager.admin_steps.create_user(user_request)
        return user_request
    return create_user

@pytest.fixture
def create_user(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    user_request.role = UserRoles.USER.value

    return user_request

