import requests
import allure

from endpoints.endpoint import Endpoint


class CreateMeme(Endpoint):
    meme_id = None

    @allure.step('Create new meme')
    def create_meme(self, payload):
        self.response = requests.post(
            f'{self.url}/meme',
            json=payload,
            headers=self.headers
        )
        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None
        if isinstance(self.json, dict):
            self.meme_id = self.json.get('id')
        else:
            self.meme_id = None
        return self.response
