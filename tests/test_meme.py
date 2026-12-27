import pytest
from data import (
    INVALID_MEME_PAYLOADS,
    INVALID_AUTH_NAMES,
    CREATE_MEME_PAYLOAD,
    CREATE_NO_TOKEN_PAYLOAD,
    UPDATE_MEME_PAYLOAD,
    UPDATE_NO_TOKEN_PAYLOAD,
    INVALID_MEME_ID,
    INVALID_AUTH_PAYLOADS
)


def test_get_all_memes(get_all_memes_endpoint):
    get_all_memes_endpoint.get_all_memes()
    get_all_memes_endpoint.check_that_status_is_200()
    get_all_memes_endpoint.check_response_list_is_not_empty()


def test_get_one_meme(get_one_meme_endpoint, meme_id):
    get_one_meme_endpoint.get_one_meme(meme_id)
    get_one_meme_endpoint.check_that_status_is_200()
    get_one_meme_endpoint.check_response_id_is_correct(meme_id)


def test_create_meme(create_meme_endpoint, delete_meme_endpoint):
    payload = CREATE_MEME_PAYLOAD
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_200()
    create_meme_endpoint.check_response_text_is_correct(payload['text'])
    create_meme_endpoint.check_response_url_is_correct(payload['url'])
    create_meme_endpoint.check_response_tags_are_correct(payload['tags'])
    create_meme_endpoint.check_response_info_is_correct(payload['info'])
    delete_meme_endpoint.delete_meme(create_meme_endpoint.meme_id)
    delete_meme_endpoint.check_that_status_is_200()


def test_create_meme_without_token(create_meme_endpoint):
    create_meme_endpoint.headers.pop('Authorization', None)
    create_meme_endpoint.create_meme(CREATE_NO_TOKEN_PAYLOAD)
    create_meme_endpoint.check_that_status_is_401()


def test_create_meme_with_missing_fields(create_meme_endpoint):
    payload = {
        'text': 'Incomplete meme'
    }
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_400()


def test_update_meme(update_meme_endpoint, get_one_meme_endpoint, meme_id):
    payload = {**UPDATE_MEME_PAYLOAD, 'id': meme_id}
    update_meme_endpoint.update_meme(meme_id, payload)
    update_meme_endpoint.check_that_status_is_200()
    update_meme_endpoint.check_response_text_is_correct(payload['text'])
    update_meme_endpoint.check_response_url_is_correct(payload['url'])
    update_meme_endpoint.check_response_tags_are_correct(payload['tags'])
    update_meme_endpoint.check_response_info_is_correct(payload['info'])
    get_one_meme_endpoint.get_one_meme(meme_id)
    get_one_meme_endpoint.check_that_status_is_200()
    get_one_meme_endpoint.check_response_text_is_correct(payload['text'])


def test_update_meme_with_invalid_id(update_meme_endpoint):
    payload = {**UPDATE_MEME_PAYLOAD, 'id': INVALID_MEME_ID}
    update_meme_endpoint.update_meme(INVALID_MEME_ID, payload)
    update_meme_endpoint.check_that_status_is_404()


def test_update_meme_without_token(update_meme_endpoint, meme_id):
    update_meme_endpoint.headers.pop('Authorization', None)
    payload = {**UPDATE_NO_TOKEN_PAYLOAD, 'id': meme_id}
    update_meme_endpoint.update_meme(meme_id, payload)
    update_meme_endpoint.check_that_status_is_401()


def test_delete_meme(delete_meme_endpoint, get_one_meme_endpoint, meme_id):
    delete_meme_endpoint.delete_meme(meme_id)
    delete_meme_endpoint.check_that_status_is_200()
    get_one_meme_endpoint.get_one_meme(meme_id)
    get_one_meme_endpoint.check_that_status_is_404()


def test_delete_meme_with_invalid_id(delete_meme_endpoint):
    delete_meme_endpoint.delete_meme(INVALID_MEME_ID)
    delete_meme_endpoint.check_that_status_is_404()


def test_delete_meme_without_token(delete_meme_endpoint):
    delete_meme_endpoint.headers.pop('Authorization')
    delete_meme_endpoint.delete_meme(INVALID_MEME_ID)
    delete_meme_endpoint.check_that_status_is_401()


def test_get_one_meme_with_invalid_id(get_one_meme_endpoint):
    get_one_meme_endpoint.get_one_meme(INVALID_MEME_ID)
    get_one_meme_endpoint.check_that_status_is_404()


def test_get_one_meme_without_token(get_one_meme_endpoint, meme_id):
    get_one_meme_endpoint.headers.pop('Authorization')
    get_one_meme_endpoint.get_one_meme(meme_id)
    get_one_meme_endpoint.check_that_status_is_401()


def test_get_all_memes_without_token(get_all_memes_endpoint):
    get_all_memes_endpoint.headers.pop('Authorization')
    get_all_memes_endpoint.get_all_memes()
    get_all_memes_endpoint.check_that_status_is_401()


def test_authorize_user(post_authorize_endpoint):
    post_authorize_endpoint.authorize('TestUser')
    post_authorize_endpoint.check_that_status_is_200()
    post_authorize_endpoint.check_that_token_is_not_none()


def test_check_valid_token(get_authorize_token_endpoint, auth_token):
    get_authorize_token_endpoint.check_token(auth_token)
    get_authorize_token_endpoint.check_that_status_is_200()


def test_check_invalid_token(get_authorize_token_endpoint):
    get_authorize_token_endpoint.check_token('invalid_token_12345')
    get_authorize_token_endpoint.check_that_status_is_404()


@pytest.mark.parametrize("invalid_payload", INVALID_MEME_PAYLOADS)
def test_create_meme_with_invalid_payload(create_meme_endpoint, invalid_payload):
    create_meme_endpoint.create_meme(invalid_payload)
    create_meme_endpoint.check_that_status_is_400()


@pytest.mark.parametrize("invalid_name", INVALID_AUTH_NAMES)
def test_authorize_with_invalid_name(post_authorize_endpoint, invalid_name):
    post_authorize_endpoint.authorize(invalid_name)
    post_authorize_endpoint.check_that_status_is_400()


@pytest.mark.parametrize("invalid_payload", INVALID_AUTH_PAYLOADS)
def test_authorize_with_invalid_payload(post_authorize_endpoint, invalid_payload):
    post_authorize_endpoint.authorize_with_payload(invalid_payload)
    post_authorize_endpoint.check_that_status_is_400()
