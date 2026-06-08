
class API:
    VERSION = 'v2'


class TransactionApi:

    def __init__(self, client):
        self._client = client

    def get_transaction_info(self, transaction_id):
        '''
        Запрос используется для получения информации по определенной транзакции из истории платежей.
        '''

        response = self._client.get(
            f'/payment-history/{API.VERSION}/transactions/{transaction_id}'
        )

        return response
