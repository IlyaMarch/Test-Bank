from random import randint
from turtledemo.forest import symRandom


class RandomNumberGenerator:

    @staticmethod
    def generate_credit_amount():
        return randint(5000,15000)

    @staticmethod
    def generate_credit_term():
        return randint(1, 12)

    @staticmethod
    def generate_credit_invalid():
        return randint(15000, 20000)

    @staticmethod
    def generate_deposit_amount():
        return randint(1000, 9000)

    @staticmethod
    def generate_deposit_invalid():
        return randint(1, 999)

    @staticmethod
    def generate_transfer_amount(deposit_amount):
        return randint(500, deposit_amount)

    @staticmethod
    def generate_transfer_invalid():
        return randint(1, 499)

    @staticmethod
    def generate_invalid_repay_amount(credit_amount):
        return randint(500, credit_amount - 1)