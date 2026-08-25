from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.repay_request import RepayRequest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrud as Credit
import pytest


@pytest.mark.api
class TestRepay:
    def test_close_credit_positive(self, db_session: Session, api_manager: ApiManager, credit_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(credit_user_request)

        assert response.balance == 0

        credit_request = CreditRequest(accountId=response.id, amount=5000, termMonths=12)
        credit_response = api_manager.user_steps.credit(credit_request, credit_user_request)

        assert credit_response.balance == 5000

        repay_request = RepayRequest(creditId=credit_response.creditId, accountId=response.id, amount=5000)
        close_credit = api_manager.user_steps.close_credit(repay_request, credit_user_request)

        assert close_credit.creditId == credit_response.creditId
        assert close_credit.amountDeposited == 5000

        credit_from_db = Credit.get_credit(db_session, response.id)
        assert credit_from_db is not None
        assert credit_from_db.balance == 0

    def test_close_credit_negative(self, db_session: Session, api_manager:ApiManager, credit_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(credit_user_request)

        assert response.balance == 0

        credit_request = CreditRequest(accountId=response.id, amount=5000, termMonths=12)
        credit_response = api_manager.user_steps.credit(credit_request, credit_user_request)

        assert credit_response.balance == 5000

        repay_request = RepayRequest(creditId=credit_response.creditId, accountId=response.id, amount=15001)
        api_manager.user_steps.close_credit_invalid(repay_request, credit_user_request)

        credit_from_db = Credit.get_credit(db_session, response.id)
        assert credit_from_db is not None
        assert credit_from_db.balance == -5000


