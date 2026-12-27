import os
import pytest

from endpoints.post_authorize import PostAuthorize
from endpoints.get_authorize_token import GetAuthorizeToken
from endpoints.get_all_meme import GetAllMemes
from endpoints.get_one_meme import GetOneMeme
from endpoints.create_meme import CreateMeme
from endpoints.update_meme import UpdateMeme
from endpoints.delete_meme import DeleteMeme
from data import DEFAULT_MEME_PAYLOAD

TOKEN_FILE = '.token'


@pytest.fixture(scope='session')
def auth_token():
    token = None

    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'r') as file:
            token = file.read().strip()

    if token:
        token_checker = GetAuthorizeToken()
        token_checker.check_token(token)
        if token_checker.response.status_code == 200:
            return token

    authorizer = PostAuthorize()

    authorizer.authorize('VeronikaNaumovich')
    authorizer.check_that_status_is_200()
    new_token = authorizer.token

    with open(TOKEN_FILE, 'w') as file:
        file.write(new_token)

    return new_token


@pytest.fixture()
def post_authorize_endpoint():
    return PostAuthorize()


@pytest.fixture()
def get_authorize_token_endpoint():
    return GetAuthorizeToken()


@pytest.fixture()
def get_all_memes_endpoint(auth_token):
    return GetAllMemes(token=auth_token)


@pytest.fixture()
def get_one_meme_endpoint(auth_token):
    return GetOneMeme(token=auth_token)


@pytest.fixture()
def create_meme_endpoint(auth_token):
    return CreateMeme(token=auth_token)


@pytest.fixture()
def update_meme_endpoint(auth_token):
    return UpdateMeme(token=auth_token)


@pytest.fixture()
def delete_meme_endpoint(auth_token):
    return DeleteMeme(token=auth_token)


@pytest.fixture()
def meme_id(create_meme_endpoint, delete_meme_endpoint, get_one_meme_endpoint):

    create_meme_endpoint.create_meme(DEFAULT_MEME_PAYLOAD)

    create_meme_endpoint.check_that_status_is_200()
    created_id = create_meme_endpoint.meme_id

    yield created_id
    get_one_meme_endpoint.get_one_meme(created_id)
    if get_one_meme_endpoint.response.status_code == 200:
        delete_meme_endpoint.delete_meme(created_id)
