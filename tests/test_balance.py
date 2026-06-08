import pytest

from models.balance_response_model import QiwiAccountsResponse


@pytest.mark.balance
def test_balance_is_positive(balance_api, person_id):

    response = balance_api.get_balance(person_id=person_id)

    assert response.status == 200

    try:
        body = response.json()
    except Exception as e:
        pytest.fail(reason=f"Нет возможности преобразовать тело ответа в словарь, {e}")

    try:
        accounts_data = QiwiAccountsResponse(**body)
    except Exception as e:
        pytest.fail(reason=f"Струтктура ответа не соответствует модели даных, {e}")

    assert len(accounts_data.accounts) > 0, "Список счетов пуст"

    for account in accounts_data.accounts:
        # Согласно документации, если hasBalance == False, то balance может быть пустым (None)
        if account.hasBalance:
            assert isinstance(account.balance.amount, (int, float))
            assert account.balance.amount > 0
