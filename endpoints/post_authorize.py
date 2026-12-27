import requests
import allure

from endpoints.endpoint import Endpoint


class PostAuthorize(Endpoint):
    token = None

    @allure.step('Authorize user by name and get token')
    def authorize(self, name):
        self.response = requests.post(
            f'{self.url}/authorize',
            json={'name': name},
            headers=self.headers
        )

        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None

        if isinstance(self.json, dict):
            self.token = self.json.get('token')
        else:
            self.token = None
        return self.response

    @allure.step('Authorize user with custom payload')
    def authorize_with_payload(self, payload):
        self.response = requests.post(
            f'{self.url}/authorize',
            json=payload,
            headers=self.headers
        )
        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None
        if isinstance(self.json, dict):
            self.token = self.json.get('token')
        else:
            self.token = None
        return self.response

    @allure.step('Check that token is not None')
    def check_that_token_is_not_none(self):
        assert self.token, "Token should not be None"
