import requests
import allure

from endpoints.endpoint import Endpoint


class GetAuthorizeToken(Endpoint):
    @allure.step('Check if token is alive')
    def check_token(self, token):
        self.response = requests.get(f'{self.url}/authorize/{token}')
        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None
        return self.response
