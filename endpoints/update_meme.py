import requests
import allure

from endpoints.endpoint import Endpoint


class UpdateMeme(Endpoint):
    @allure.step('Update existing meme')
    def update_meme(self, meme_id, payload):
        self.response = requests.put(
            f'{self.url}/meme/{meme_id}',
            json=payload,
            headers=self.headers
        )
        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None
        return self.response
