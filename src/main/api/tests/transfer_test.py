import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.db.crud.transaction_crud import TransactionCrud as Transaction
from src.main.api.generators.num_generator import RandomNumberGenerator
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestTransfer:
    def test_transfer_positive(self, db_session: Session, api_manager: ApiManager, create_account,deposit_account, create_user_request: CreateUserRequest, deposit_amount: float):
        transfer_amount = RandomNumberGenerator.generate_transfer_amount(deposit_amount)

        transfer_request = TransferRequest(fromAccountId= deposit_account.id, toAccountId=create_account.id, amount=transfer_amount)
        transfer_response = api_manager.user_steps.transfer(transfer_request, create_user_request)

        expected_balance = deposit_amount - transfer_amount

        assert transfer_response.fromAccountIdBalance == expected_balance, "Ожидаем что баланс отправителя уменьшится на сумму перевода"

        transfer_from_db = Transaction.get_transaction(db_session,deposit_account.id,create_account.id)
        assert transfer_from_db.amount == transfer_amount, "Ожидаем что сумма транзакции в БД будет равна сумме перевода"

    def test_transfer_negative(self, db_session: Session, api_manager: ApiManager, create_account,deposit_account, create_user_request):
        transfer_amount = RandomNumberGenerator.generate_transfer_invalid()
        account_before = Account.get_account_by_id(db_session, deposit_account.id)
        balance_before = account_before.balance

        transfer_request = TransferRequest(fromAccountId=deposit_account.id, toAccountId=create_account.id, amount= transfer_amount)
        api_manager.user_steps.transfer_invalid(transfer_request, create_user_request)

        account_after = Account.get_account_by_id(db_session, deposit_account.id)
        balance_after = account_after.balance
        assert balance_before == balance_after, "Ожидаем что баланс отправителя не изменится после невалидного теста"

