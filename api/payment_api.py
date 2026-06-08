
class API:
    VERSION = 'v2'


class PaymentApi:

    def __init__(self, client):
        self._client = client

    def create_payment(self, payload: dict):
        '''
        Платеж по свободным реквизитам
        Оплата услуг коммерческих организаций по их банковским реквизитам.
        '''

        response = self._client.post(
            f'/sinap/api/{API.VERSION}/terms/1717/payments',
            payload
        )

        return response
