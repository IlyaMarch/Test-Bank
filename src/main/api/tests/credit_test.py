from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_request import CreditRequest
import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrud as Credit


@pytest.mark.api
class TestCredit:
    def test_credit_positive(self,db_session:Session, api_manager: ApiManager, credit_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(credit_user_request)

        assert response.balance == 0

        credit_request = CreditRequest(accountId = response.id, amount = 5000, termMonths = 12)
        credit_response = api_manager.user_steps.credit(credit_request, credit_user_request)

        assert credit_response.termMonths == 12
        assert credit_response.amount == 5000

        credit_from_db = Credit.get_credit(db_session, response.id)
        assert credit_from_db is not None
        assert credit_from_db.balance == -5000

    def test_credit_negative(self,db_session: Session,api_manager: ApiManager, credit_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(credit_user_request)

        assert response.balance == 0

        credit_request = CreditRequest(accountId=response.id, amount=15001, termMonths=12)
        api_manager.user_steps.credit_invalid(credit_request, credit_user_request)

        credit_from_db = Credit.get_credit(db_session, response.id)
        assert credit_from_db is None



