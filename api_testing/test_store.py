import random
from datetime import datetime, timezone

import pytest

from base_request import BaseRequest, BASE_URL_PETSTORE


@pytest.fixture(scope='module')
def base_request():
    return BaseRequest(BASE_URL_PETSTORE)


@pytest.fixture
def order_data(base_request):
    """Данные заказа; после теста заказ удаляется.

    По документации Petstore для GET /store/order/{id} подходят id от 1 до 10.
    """
    data = {
        'id': random.randint(1, 10),
        'petId': random.randint(1, 1000),
        'quantity': 2,
        'shipDate': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000+0000'),
        'status': 'placed',
        'complete': True,
    }
    yield data
    base_request.delete('store/order', data['id'], expected_error=True)


@pytest.fixture
def created_order(base_request, order_data):
    """Заказ, уже созданный на сервере (для GET / DELETE)."""
    base_request.post('store/order', body=order_data, as_json=True)
    return order_data


# остатки питомцев по статусам
def test_get_inventory(base_request):
    inventory = base_request.get('store/inventory')

    assert isinstance(inventory, dict)
    assert all(isinstance(count, int) for count in inventory.values())


# создание заказа
def test_place_order(base_request, order_data):
    # в ответе на создание заказа нет поля message, поэтому post вернёт тело заказа
    order = base_request.post('store/order', body=order_data, as_json=True)

    assert order['id'] == order_data['id']
    assert order['petId'] == order_data['petId']
    assert order['quantity'] == order_data['quantity']
    assert order['status'] == 'placed'
    assert order['complete'] is True


# получение заказа по id
def test_get_order(base_request, created_order):
    order = base_request.get('store/order', created_order['id'])

    assert order['id'] == created_order['id']
    assert order['petId'] == created_order['petId']
    assert order['quantity'] == created_order['quantity']


# удаление заказа
def test_delete_order(base_request, created_order):
    message = base_request.delete('store/order', created_order['id'])
    assert message == str(created_order['id'])

    order = base_request.get('store/order', created_order['id'], expected_error=True)
    assert 'not found' in order['message'].lower()
