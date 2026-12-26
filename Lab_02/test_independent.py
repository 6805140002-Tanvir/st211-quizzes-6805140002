from bank import BankAccount


def test_deposit_independent():
    # Arrange
    account = BankAccount(100)

    # Act
    account.deposit(50)

    # Assert
    assert account.balance == 150


def test_withdraw_independent():
    # Arrange
    account = BankAccount(100)

    # Act
    account.withdraw(30)

    # Assert
    assert account.balance == 70
