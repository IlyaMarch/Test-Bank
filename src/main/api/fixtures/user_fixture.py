import pytest

from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.enums.user_role import UserRoles
from src.main.api.models.credit_request import CreditRequest
from src.main.api.generators.num_generator import RandomNumberGenerator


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
def create_credit_account(api_manager, credit_user_request):
    credit_account_response = api_manager.user_steps.create_account(credit_user_request)

    return credit_account_response


@pytest.fixture
def create_account(api_manager, create_user_request):
    create_account_response = api_manager.user_steps.create_account(create_user_request)

    return create_account_response


@pytest.fixture
def open_credit(api_manager, create_credit_account, credit_user_request):
    amount = RandomNumberGenerator.generate_credit_amount()
    term_month = RandomNumberGenerator.generate_credit_term()

    account_response = create_credit_account
    credit_request = CreditRequest(accountId=account_response.id, amount=amount, termMonths=term_month)
    credit_response = api_manager.user_steps.credit(credit_request, credit_user_request)

    return credit_response


@pytest.fixture
def deposit_account(api_manager, create_user_request, deposit_amount):
    account = api_manager.user_steps.create_account(create_user_request)

    deposit_request = DepositRequest(accountId=account.id, amount=deposit_amount)
    api_manager.user_steps.deposit(deposit_request, create_user_request)

    return account

@pytest.fixture
def deposit_amount():
    return RandomNumberGenerator.generate_deposit_amount()
