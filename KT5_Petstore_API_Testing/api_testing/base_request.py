import requests
import pprint
import time

BASE_URL_PETSTORE = 'https://petstore.swagger.io/v2'


class BaseRequest:
    def __init__(self, base_url):
        self.base_url = base_url
        # было: бесконечный цикл повторов; теперь число попыток ограничено
        self.max_attempts = 5
        self.retry_delay = 1
        # set headers, authorisation etc

    def _url(self, endpoint, endpoint_id=None):
        # endpoint_id необязателен: POST /user, GET /store/inventory идут без id
        url = f'{self.base_url}/{endpoint}'
        if endpoint_id is not None:
            url = f'{url}/{endpoint_id}'
        return url

    @staticmethod
    def _json(response):
        # у некоторых ответов Petstore (например, 404 на DELETE) тело пустое
        try:
            return response.json()
        except ValueError:
            return {}

    @staticmethod
    def _message_or_body(data):
        # как в оригинале возвращаем поле message; если его нет
        # (например, ответ на создание заказа) - возвращаем тело целиком
        if isinstance(data, dict) and 'message' in data:
            return data['message']
        return data

    def _request(self, url, request_type, data=None, json_body=None, expected_error=False):
        # публичный стенд иногда отвечает не сразу, поэтому, как и в оригинале,
        # повторяем запрос, пока не придёт 200 (если ошибка не ожидается)
        for _ in range(self.max_attempts):
            if request_type == 'GET':
                response = requests.get(url, timeout=10)
            elif request_type == 'POST':
                response = requests.post(url, data=data, json=json_body, timeout=10)
            elif request_type == 'PUT':
                response = requests.put(url, data=data, json=json_body, timeout=10)
            else:
                response = requests.delete(url, timeout=10)

            if expected_error or response.status_code == 200:
                break
            time.sleep(self.retry_delay)

        # log part
        pprint.pprint(f'{request_type} example')
        pprint.pprint(response.url)
        pprint.pprint(response.status_code)
        pprint.pprint(response.reason)
        pprint.pprint(response.text)
        pprint.pprint(self._json(response))
        pprint.pprint('**********')

        if not expected_error and response.status_code != 200:
            raise AssertionError(
                f'{request_type} {url}: за {self.max_attempts} попыток не получен 200, '
                f'последний ответ {response.status_code} {response.text}')
        return response

    def get(self, endpoint, endpoint_id=None, expected_error=False):
        url = self._url(endpoint, endpoint_id)
        response = self._request(url, 'GET', expected_error=expected_error)
        return response.json()

    def post(self, endpoint, endpoint_id=None, body=None, as_json=False):
        # as_json=False - тело уходит формой (как в исходном примере POST /pet/{id});
        # as_json=True  - тело уходит JSON (нужно для POST /user и POST /store/order)
        url = self._url(endpoint, endpoint_id)
        if as_json:
            response = self._request(url, 'POST', json_body=body)
        else:
            response = self._request(url, 'POST', data=body)
        return self._message_or_body(response.json())

    def put(self, endpoint, endpoint_id=None, body=None):
        # PUT в оригинале не было; тело всегда уходит JSON
        url = self._url(endpoint, endpoint_id)
        response = self._request(url, 'PUT', json_body=body)
        return self._message_or_body(response.json())

    def delete(self, endpoint, endpoint_id=None, expected_error=False):
        url = self._url(endpoint, endpoint_id)
        response = self._request(url, 'DELETE', expected_error=expected_error)
        return self._json(response).get('message')


if __name__ == '__main__':
    # исходный пример из репозитория; раньше выполнялся при импорте модуля,
    # теперь запускается только при python base_request.py
    base_request = BaseRequest(BASE_URL_PETSTORE)

    pet_info = base_request.get('pet', 1)
    pprint.pprint(pet_info)
    pass

    data = {'name': 'Barsic'}
    pet_id = base_request.post('pet', 1, data)
    pet_info = base_request.get('pet', pet_id)
    assert data['name'] == pet_info['name']
    pass

    request_id = base_request.delete('pet', 1)
    pet_info = base_request.get('pet', request_id, expected_error=True)
    pprint.pprint(pet_info)
