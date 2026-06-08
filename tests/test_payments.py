import pytest
import time

from config import Config
from utils.data_generator import PaymentData
from models.payment_response_model import PaymentTransactionResponse
from models.transaction_history_response_model import QiwiTransaction


@pytest.mark.payment
@pytest.mark.parametrize('amount', [1.0])
def test_payment_creation_and_execution(payment_api, transaction_api, payment_id, amount):

    payload = PaymentData.generate_payment_request_body(payment_id=payment_id, amount=amount)

    create_payment_response = payment_api.create_payment(payload)

    assert create_payment_response.status == 200

    try:
        create_payment_response_body = create_payment_response.json()
    except Exception as e:
        pytest.fail(reason=f"Нет возможности преобразовать тело ответа в словарь, {e}")

    try:
        payment_data = PaymentTransactionResponse(**create_payment_response_body)
    except Exception as e:
        pytest.fail(reason=f"Струтктура ответа не соответствует модели даных, {e}")

    assert payment_data.id == payment_id
    assert payment_data.sum.amount == amount
    assert payment_data.sum.currency == 643

    # Сохраняем transaction.id для подтверждения
    transaction_id = payment_data.transaction.id
    assert transaction_id is not None and transaction_id != ""

    elapsed = 0

    while elapsed < Config.MAX_WAIT:

        transaction_info_response = transaction_api.get_transaction_info(transaction_id=transaction_id)

        assert transaction_info_response.status == 200

        try:
            transaction_info_response_body = transaction_info_response.json()
        except Exception as e:
            pytest.fail(reason=f"Нет возможности преобразовать тело ответа в словарь, {e}")

        try:
            transaction_info_data = QiwiTransaction(**transaction_info_response_body)
        except Exception as e:
            pytest.fail(reason=f"Струтктура ответа не соответствует модели даных, {e}")
        
        status = transaction_info_data.status

        if status == "SUCCESS":
            break
        elif status == "ERROR":
            pytest.fail(reason='Транзакция упала с ошибкой')
        time.sleep(Config.POLL_INTERVAL)
        elapsed += Config.POLL_INTERVAL
    else:
        pytest.fail(f"После ожидания транзакция всё ещё статусе {status}")
    