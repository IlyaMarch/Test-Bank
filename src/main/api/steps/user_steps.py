from src.main.api.foundation.endpoint import Endpoint
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.repay_request import RepayRequest
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps
from src.main.api.fixtures.user_fixture import create_user_request
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.foundation.requesters.crud_requester import CrudRequester


class UserSteps(BaseSteps):
    def create_account(self,create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username,password = create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit(self, deposit_request: DepositRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def deposit_invalid(self, deposit_request: DepositRequest, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(deposit_request)
        return response

    def transfer(self, transfer_request: TransferRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_invalid(self, transfer_request: TransferRequest, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_bad()
        ).post(transfer_request)
        return response

    def credit(self, credit_request: CreditRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.CREDIT,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def credit_invalid(self, credit_request: CreditRequest, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.CREDIT,
            ResponseSpecs.request_bad()
        ).post(credit_request)
        return response

    def close_credit(self, repay_request: RepayRequest, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.CLOSE_CREDIT,
            ResponseSpecs.request_ok()
        ).post(repay_request)
        return response

    def close_credit_invalid(self, repay_request: RepayRequest, create_user_request: CreateUserRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username = create_user_request.username, password = create_user_request.password),
            Endpoint.CLOSE_CREDIT,
            ResponseSpecs.request_invalid()
        ).post(repay_request)
        return response


