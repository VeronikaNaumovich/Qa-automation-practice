CREATE_MEME_PAYLOAD = {
    'text': 'Fresh meme',
    'url': 'https://example.com/fresh.jpg',
    'tags': ['new', 'test'],
    'info': {'color': 'green'}
}

CREATE_NO_TOKEN_PAYLOAD = {
    'text': 'Meme without token',
    'url': 'https://example.com/no_token.jpg',
    'tags': ['unauth'],
    'info': {'color': 'red'}
}

UPDATE_MEME_PAYLOAD = {
    'text': 'Updated meme text',
    'url': 'https://example.com/updated.jpg',
    'tags': ['updated'],
    'info': {'status': 'updated'}
}

UPDATE_NO_TOKEN_PAYLOAD = {
    'text': 'Updated without token',
    'url': 'https://example.com/no_token.jpg',
    'tags': ['unauth'],
    'info': {'status': 'unauth'}
}

INVALID_MEME_ID = 999999999

DEFAULT_MEME_PAYLOAD = {
    'text': 'Generic meme for test',
    'url': 'https://example.com/meme.jpg',
    'tags': ['test'],
    'info': {'author': 'Veronika'}
}
DELETE_MEME_PAYLOAD = {
    'text': 'Meme to delete',
    'url': 'https://example.com/delete.jpg',
    'tags': ['temp'],
    'info': {'reason': 'test delete'}
}

INVALID_MEME_PAYLOADS = [
    {'text': {}, 'url': 'https://example.com/a.jpg', 'tags': ['test'], 'info': {'a': 'b'}},
    {'text': 12345, 'url': 'https://example.com/a.jpg', 'tags': ['test'], 'info': {'a': 'b'}},
    {'text': 'ok', 'url': {}, 'tags': ['test'], 'info': {'a': 'b'}},
    {'text': 'ok', 'url': 'https://example.com/a.jpg', 'tags': 'not_a_list', 'info': {'a': 'b'}},
    {'text': 'ok', 'url': 'https://example.com/a.jpg', 'tags': ['test'], 'info': 'not_a_dict'},
    {'text': 'Incomplete meme'},
]

INVALID_AUTH_NAMES = [
    {},
    12345,
    ['list_instead_of_str'],
]

INVALID_AUTH_PAYLOADS = [
    {},
    {"wrong_field": "TestUser"},
]