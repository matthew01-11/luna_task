
class API:
    VERSION = 'v2'


class BalanceApi:

    def __init__(self, client):
        self._client = client

    def get_balance(self, person_id):
        '''
        Запрос выгружает текущие балансы счетов QIWI Кошелька.
        personId - номер кошелька без знака "+"
        '''
        
        response = self._client.get(
            f"/funding-sources/{API.VERSION}/persons/{person_id}/accounts"
        )

        return response
