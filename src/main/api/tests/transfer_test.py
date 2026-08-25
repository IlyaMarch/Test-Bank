import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.db.crud.transaction_crud import TransactionCrud as Transaction
from collections.abc import Callable


@pytest.mark.api
class TestTransfer:
    def test_transfer_positive(self, db_session: Session, api_manager: ApiManager, fabric_user_request: Callable):
        user1_request = fabric_user_request()
        user1 = api_manager.user_steps.create_account(user1_request)

        assert user1.balance == 0

        deposit_request = DepositRequest(accountId=user1.id, amount=1000)
        deposit_response = api_manager.user_steps.deposit(deposit_request, user1_request)

        assert deposit_response.balance == 1000

        user2_request = fabric_user_request()
        user2 = api_manager.user_steps.create_account(user2_request)

        transfer_request = TransferRequest(fromAccountId=user1.id, toAccountId=user2.id, amount=500)
        transfer_response = api_manager.user_steps.transfer(transfer_request, user1_request)

        assert transfer_response.fromAccountIdBalance == 500

        transfer_from_db = Transaction.get_transaction(db_session, user1.id, user2.id)
        assert transfer_from_db is not None
        assert transfer_from_db.amount == 500

    def test_transfer_negative(self, db_session: Session, api_manager: ApiManager, fabric_user_request: Callable):
        user1_request = fabric_user_request()
        user1 = api_manager.user_steps.create_account(user1_request)

        assert user1.balance == 0

        deposit_request = DepositRequest(accountId=user1.id, amount=1000)
        deposit_response = api_manager.user_steps.deposit(deposit_request, user1_request)

        assert deposit_response.balance == 1000

        user2_request = fabric_user_request()
        user2 = api_manager.user_steps.create_account(user2_request)

        transfer_request = TransferRequest(fromAccountId=user1.id, toAccountId=user2.id, amount=499)
        api_manager.user_steps.transfer_invalid(transfer_request, user1_request)

        transfer_from_db = Transaction.get_transaction(db_session, user1.id, user2.id)
        assert transfer_from_db is None
