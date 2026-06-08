import pytest
import time

from playwright.sync_api import sync_playwright

from config import Config

from api.client import ApiClient
from api.balance_api import BalanceApi
from api.payment_api import PaymentApi
from api.transaction_api import TransactionApi


@pytest.fixture(scope="session")
def request_context():

    with sync_playwright() as playwright:

        context = playwright.request.new_context(
            base_url=Config.BASE_URL
        )

        yield context

        context.dispose()


@pytest.fixture
def api_client(request_context):
    return ApiClient(request_context)


@pytest.fixture
def balance_api(api_client):
    return BalanceApi(api_client)


@pytest.fixture
def payment_api(api_client):
    return PaymentApi(api_client)


@pytest.fixture
def transaction_api(api_client):
    return TransactionApi(api_client)


@pytest.fixture
def person_id():
    return Config.WALLET


@pytest.fixture
def payment_id():
    payment_id = int(1000 * time.time())
    return str(payment_id)
