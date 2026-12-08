import pytest

from calculation import add, subtract, multiply, divide, BankAccount

@pytest.fixture()
def zero_bank_account():
    return BankAccount()

@pytest.fixture()
def bank_account():
    return BankAccount(50)

@pytest.mark.parametrize(
    "num1, num2, expected",
    [
        (4, 5, 9),
        (1, 2, 3),
        (0, 0, 0)
    ]
)
def test_add(num1, num2, expected):
    assert expected == add(num1, num2)


def test_subtract():
    assert 2 == subtract(4, 2)  

def test_multiply():
    assert 6 == multiply(2, 3)

def test_divide():  
    assert 2 == divide(4, 2)

def test_initial_balance(zero_bank_account):
    assert zero_bank_account.balance == 0

def test_initial_balance_with_amount(bank_account):
    assert bank_account.balance == 50