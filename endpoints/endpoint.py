import allure


class Endpoint:
    url = 'http://memesapi.course.qa-practice.com'
    response = None
    json = None

    def __init__(self, token=None):
        self.headers = {'Content-Type': 'application/json'}
        if token:
            self.headers['Authorization'] = token

    @allure.step('Check that status code is 200')
    def check_that_status_is_200(self):
        assert self.response.status_code == 200

    @allure.step('Check that status code is 400')
    def check_that_status_is_400(self):
        assert self.response.status_code == 400

    @allure.step('Check that status code is 401')
    def check_that_status_is_401(self):
        assert self.response.status_code == 401

    @allure.step('Check that status code is 404')
    def check_that_status_is_404(self):
        assert self.response.status_code == 404

    @allure.step('Check that text matches sent text')
    def check_response_text_is_correct(self, text):
        assert self.json['text'] == text

    @allure.step('Check that url matches sent url')
    def check_response_url_is_correct(self, url):
        assert self.json['url'] == url

    @allure.step('Check that tags match sent tags')
    def check_response_tags_are_correct(self, tags):
        assert self.json['tags'] == tags

    @allure.step('Check that id matches expected id')
    def check_response_id_is_correct(self, meme_id):
        assert self.json['id'] == meme_id

    @allure.step('Check that info matches sent info')
    def check_response_info_is_correct(self, info):
        assert self.json['info'] == info

    @allure.step('Check that response is a list')
    def check_response_is_list(self):
        assert isinstance(self.json, list), f'Expected list, got {type(self.json).__name__}'

    @allure.step('Check that response list is not empty')
    def check_response_list_is_not_empty(self):
        assert len(self.json) > 0, 'Response list should not be empty'