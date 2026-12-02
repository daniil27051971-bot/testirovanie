import random
import uuid

import pytest

from base_request import BaseRequest, BASE_URL_PETSTORE


@pytest.fixture(scope='module')
def base_request():
    return BaseRequest(BASE_URL_PETSTORE)


@pytest.fixture
def user_data(base_request):
    """Уникальные данные пользователя; после теста пользователь удаляется."""
    data = {
        'id': random.randint(10 ** 6, 10 ** 9),
        'username': f'qa_user_{uuid.uuid4().hex[:8]}',
        'firstName': 'Ivan',
        'lastName': 'Petrov',
        'email': 'ivan.petrov@example.com',
        'password': 'Passw0rd!',
        'phone': '+79990000000',
        'userStatus': 1,
    }
    yield data
    base_request.delete('user', data['username'], expected_error=True)


@pytest.fixture
def created_user(base_request, user_data):
    """Пользователь, уже созданный на сервере (для GET / PUT / DELETE)."""
    base_request.post('user', body=user_data, as_json=True)
    return user_data


# создание пользователя
def test_create_user(base_request, user_data):
    message = base_request.post('user', body=user_data, as_json=True)
    assert message == str(user_data['id'])

    user_info = base_request.get('user', user_data['username'])
    assert user_info['username'] == user_data['username']


# получение пользователя по имени
def test_get_user(base_request, created_user):
    user_info = base_request.get('user', created_user['username'])

    assert user_info['id'] == created_user['id']
    assert user_info['username'] == created_user['username']
    assert user_info['email'] == created_user['email']
    assert user_info['firstName'] == created_user['firstName']


# изменение пользователя
def test_update_user(base_request, created_user):
    new_data = {**created_user, 'firstName': 'Petr', 'email': 'petr.new@example.com'}

    message = base_request.put('user', created_user['username'], new_data)
    assert message == str(created_user['id'])

    user_info = base_request.get('user', created_user['username'])
    assert user_info['firstName'] == 'Petr'
    assert user_info['email'] == 'petr.new@example.com'


# удаление пользователя
def test_delete_user(base_request, created_user):
    message = base_request.delete('user', created_user['username'])
    assert message == created_user['username']

    user_info = base_request.get('user', created_user['username'], expected_error=True)
    assert 'not found' in user_info['message'].lower()
