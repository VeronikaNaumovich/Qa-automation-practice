import requests
import allure

from endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step('Delete meme by id')
    def delete_meme(self, meme_id):
        self.response = requests.delete(
            f'{self.url}/meme/{meme_id}',
            headers=self.headers
        )
        try:
            self.json = self.response.json()
        except ValueError:
            self.json = None
        return self.response
