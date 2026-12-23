def test_get_all_memes(get_all_memes_endpoint):
    get_all_memes_endpoint.get_all_memes()
    get_all_memes_endpoint.check_that_status_is_200()


def test_get_one_meme(get_one_meme_endpoint, meme_id):
    get_one_meme_endpoint.get_one_meme(meme_id)
    get_one_meme_endpoint.check_that_status_is_200()
    get_one_meme_endpoint.check_response_id_is_correct(meme_id)


def test_create_meme(create_meme_endpoint, delete_meme_endpoint):
    payload = {
        'text': 'Fresh meme',
        'url': 'https://example.com/fresh.jpg',
        'tags': ['new', 'test'],
        'info': {'color': 'green'}
    }
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_200()
    create_meme_endpoint.check_response_text_is_correct(payload['text'])
    create_meme_endpoint.check_response_url_is_correct(payload['url'])
    create_meme_endpoint.check_response_tags_are_correct(payload['tags'])
    create_meme_endpoint.check_response_info_is_correct(payload['info'])
    delete_meme_endpoint.delete_meme(create_meme_endpoint.meme_id)
    delete_meme_endpoint.check_that_status_is_200()


def test_create_meme_without_token(create_meme_endpoint):
    create_meme_endpoint.headers.pop('Authorization')
    payload = {
        'text': 'Meme without token',
        'url': 'https://example.com/no_token.jpg',
        'tags': ['unauth'],
        'info': {'color': 'red'}
    }
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_401()


def test_create_meme_with_missing_fields(create_meme_endpoint):
    payload = {
        'text': 'Incomplete meme'
    }
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_400()


def test_update_meme(update_meme_endpoint, get_one_meme_endpoint, meme_id):
    payload = {
        'id': meme_id,
        'text': 'Updated meme text',
        'url': 'https://example.com/updated.jpg',
        'tags': ['updated'],
        'info': {'status': 'updated'}
    }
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
    invalid_id = 999999999
    payload = {
        'id': invalid_id,
        'text': 'Updated meme text',
        'url': 'https://example.com/updated.jpg',
        'tags': ['updated'],
        'info': {'status': 'updated'}
    }
    update_meme_endpoint.update_meme(invalid_id, payload)
    update_meme_endpoint.check_that_status_is_404()


def test_update_meme_without_token(update_meme_endpoint, meme_id):
    update_meme_endpoint.headers.pop('Authorization')
    payload = {
        'id': meme_id,
        'text': 'Updated without token',
        'url': 'https://example.com/no_token.jpg',
        'tags': ['unauth'],
        'info': {'status': 'unauth'}
    }
    update_meme_endpoint.update_meme(meme_id, payload)
    update_meme_endpoint.check_that_status_is_401()


def test_delete_meme(create_meme_endpoint, delete_meme_endpoint, get_one_meme_endpoint):
    payload = {
        'text': 'Meme to delete',
        'url': 'https://example.com/delete.jpg',
        'tags': ['temp'],
        'info': {'reason': 'test delete'}
    }
    create_meme_endpoint.create_meme(payload)
    create_meme_endpoint.check_that_status_is_200()
    new_meme_id = create_meme_endpoint.meme_id
    delete_meme_endpoint.delete_meme(new_meme_id)
    delete_meme_endpoint.check_that_status_is_200()

    get_one_meme_endpoint.get_one_meme(new_meme_id)
    get_one_meme_endpoint.check_that_status_is_404()


def test_delete_meme_with_invalid_id(delete_meme_endpoint):
    delete_meme_endpoint.delete_meme(999999999)
    delete_meme_endpoint.check_that_status_is_404()


def test_delete_meme_without_token(delete_meme_endpoint):
    delete_meme_endpoint.headers.pop('Authorization')
    delete_meme_endpoint.delete_meme(999999999)
    delete_meme_endpoint.check_that_status_is_401()


def test_get_one_meme_with_invalid_id(get_one_meme_endpoint):
    get_one_meme_endpoint.get_one_meme(999999999)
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
