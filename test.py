"""
Transfer money between two accounts.
"""


def transfer_money_2(
    accounts: dict[str, float], sender: str, receiver: str, amount: float
) -> bool:
    if sender not in accounts or receiver not in accounts:
        return False

    if accounts[sender] < amount:
        return False

    accounts[sender] -= amount

    if receiver == "blocked":
        return False

    accounts[receiver] += amount
    return True
