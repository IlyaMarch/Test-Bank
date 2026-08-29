import pytest
from sqlalchemy.orm import Session

from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.generators.num_generator import RandomNumberGenerator


@pytest.mark.api
class TestDeposit:
    def test_deposit_positive(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_account: CreateAccountResponse):
        amount = RandomNumberGenerator.generate_deposit_amount()

        deposit_request = DepositRequest(accountId=create_account.id, amount=amount)
        deposit_response = api_manager.user_steps.deposit(deposit_request, create_user_request)

        assert deposit_response.balance == amount, "Ожидаем что баланс пополнился на внесенную сумму"

        account_from_db = Account.get_account_by_id(db_session, create_account.id)
        assert account_from_db.balance == amount, "Ожидаем что баланс счёта в БД будет равен внесённой сумме"

    def test_deposit_negative(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_account: CreateAccountResponse):
        amount = RandomNumberGenerator.generate_deposit_invalid()
        balance_before = create_account.balance

        deposit_request = DepositRequest(accountId=create_account.id, amount=amount)
        api_manager.user_steps.deposit_invalid(deposit_request, create_user_request)

        account_from_db = Account.get_account_by_id(db_session, create_account.id)
        assert account_from_db.balance == balance_before, "Ожидаем что баланс счёта не изменится после невалидного теста"



