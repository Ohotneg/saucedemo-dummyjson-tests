import requests
from config.settings import BASE_URL


class APIClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint, params=None):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            params=params
        )

    def post(self, endpoint, json=None):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            json=json
        )

    def put(self, endpoint, json=None):
        return self.session.put(
            f"{self.base_url}{endpoint}",
            json=json
        )

    def patch(self, endpoint, json=None):
        return self.session.patch(
            f"{self.base_url}{endpoint}",
            json=json
        )

    def delete(self, endpoint):
        return self.session.delete(
            f"{self.base_url}{endpoint}"
        )
