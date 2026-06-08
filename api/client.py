from config import Config


class ApiClient:

    def __init__(self, request_context):
        self._request = request_context

        self._headers = {
            "Authorization": f"Bearer {Config.TOKEN}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    def get(self, endpoint):
        return self._request.get(
            endpoint,
            headers=self._headers
        )

    def post(self, endpoint, data):
        return self._request.post(
            endpoint,
            headers=self._headers,
            data=data
        )
