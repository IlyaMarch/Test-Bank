from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.credit_request import CreditRequest
import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrud as Credit
from src.main.api.generators.num_generator import RandomNumberGenerator
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_account_response import CreateAccountResponse


@pytest.mark.api
class TestCredit:
    def test_credit_positive(self,db_session:Session, api_manager: ApiManager, credit_user_request: CreateUserRequest, create_credit_account: CreateAccountResponse):
        amount = RandomNumberGenerator.generate_credit_amount()
        term_months = RandomNumberGenerator.generate_credit_term()

        credit_request = CreditRequest(accountId = create_credit_account.id, amount = amount, termMonths = term_months)
        credit_response = api_manager.user_steps.credit(credit_request, credit_user_request)

        assert credit_response.termMonths == term_months, "Ожидаем что срок соотсветсвует запрошенному"
        assert credit_response.amount == amount, "Ожидаем что сумма соостветсвует заппрошенной"

        credit_from_db = Credit.get_credit(db_session, create_credit_account.id)
        assert credit_from_db.amount == amount,  "Ожидаем что сумма кредита в БД будет равна переданной сумме"

    def test_credit_negative(self,db_session: Session,api_manager: ApiManager, credit_user_request: CreateUserRequest, create_credit_account: CreateAccountResponse):
        amount = RandomNumberGenerator.generate_credit_invalid()
        term_months = RandomNumberGenerator.generate_credit_term()
        balance_before = create_credit_account.balance

        credit_request = CreditRequest(accountId=create_credit_account.id, amount=amount, termMonths=term_months)
        api_manager.user_steps.credit_invalid(credit_request, credit_user_request)

        account_from_db = Account.get_account_by_id(db_session, create_credit_account.id)
        assert account_from_db.balance == balance_before, "Ожидаем что баланс счёта не изменится после невалидного теста"




