import pytest
import time


@pytest.mark.health
def test_service_health(api_client):

    start = time.time()
    
    response = api_client.get(
        "/payment-history/v2/persons/79999999999/payments"
    )

    elapsed = time.time() - start

    assert response.status == 200

    assert elapsed < 3

    assert "application/json" in response.headers["content-type"]

    response_body = response.json()

    assert isinstance(response_body, dict)

    assert "data" in response_body
