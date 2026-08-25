import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestDeposit:
    def test_deposit_positive(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0

        deposit_request = DepositRequest(accountId=response.id, amount=1000.5)
        deposit_response = api_manager.user_steps.deposit(deposit_request, create_user_request)

        assert deposit_response.balance == 1000.5

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db is not None
        assert account_from_db.balance == 1000.5

    def test_deposit_negative(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0

        deposit_request = DepositRequest(accountId=response.id, amount=900)
        api_manager.user_steps.deposit_invalid(deposit_request, create_user_request)

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db is not None
        assert account_from_db.balance == 0



