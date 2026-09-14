from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.repay_request import RepayRequest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrud as Credit
import pytest
from src.main.api.generators.num_generator import RandomNumberGenerator
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.credit_response import CreditResponse


@pytest.mark.api
class TestRepay:
    def test_close_credit_positive(self, db_session: Session, api_manager: ApiManager, credit_user_request: CreateUserRequest, open_credit: CreditResponse):
        repay_request = RepayRequest(creditId=open_credit.creditId, accountId=open_credit.id, amount=open_credit.amount)
        close_credit = api_manager.user_steps.close_credit(repay_request, credit_user_request)

        assert close_credit.amountDeposited == open_credit.amount, "Ожидаем что внесённая сумма будет равна полной сумме кредита"

        expected_balance = open_credit.balance - close_credit.amountDeposited

        credit_from_db = Credit.get_credit(db_session, open_credit.id)
        assert credit_from_db.balance == expected_balance, "Ожидаем что после погашения баланс кредита уменьшится на внесённую сумму"

    def test_close_credit_negative(self, db_session: Session, api_manager:ApiManager, credit_user_request: CreateUserRequest, open_credit: CreditResponse):
        repay_amount = RandomNumberGenerator.generate_invalid_repay_amount(open_credit.amount)
        balance_before = open_credit.balance

        repay_request = RepayRequest(creditId=open_credit.creditId, accountId=open_credit.id, amount=repay_amount)
        api_manager.user_steps.close_credit_invalid(repay_request, credit_user_request)

        account_from_db = Account.get_account_by_id(db_session, open_credit.id)
        assert account_from_db.balance == balance_before, "Ожидаем что баланс не поменялся после невалидного теста"



