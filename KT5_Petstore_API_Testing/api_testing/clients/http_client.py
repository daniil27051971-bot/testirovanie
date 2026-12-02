
import allure
import httpx


class HTTPClient(httpx.Client):
    def __init__(self, *args, **kwargs):
        event_hooks = kwargs.pop("event_hooks", {})
        response_hooks = list(event_hooks.get("response", []))
        response_hooks.append(self._attach_request_response)
        event_hooks["response"] = response_hooks

        super().__init__(*args, event_hooks=event_hooks, **kwargs)

    @staticmethod
    def _attach_request_response(response: httpx.Response):
        # Загружаем тело ответа, чтобы его можно было прочитать
        response.read()

        request = response.request

        request_body = request.content.decode(
            "utf-8", errors="replace"
        )

        response_body = response.text

        allure.attach(
            f"{request.method} {request.url}\n\n"
            f"Headers:\n{dict(request.headers)}\n\n"
            f"Body:\n{request_body}",
            name="Request",
            attachment_type=allure.attachment_type.TEXT,
        )

        allure.attach(
            f"Status: {response.status_code}\n"
            f"Headers:\n{dict(response.headers)}\n\n"
            f"Body:\n{response_body}",
            name="Response",
            attachment_type=allure.attachment_type.TEXT,
        )

    @allure.step("GET запрос: {url}")
    def get(self, url, **kwargs):
        return super().get(url, **kwargs)

    @allure.step("POST запрос: {url}")
    def post(self, url, **kwargs):
        return super().post(url, **kwargs)

    @allure.step("PUT запрос: {url}")
    def put(self, url, **kwargs):
        return super().put(url, **kwargs)

    @allure.step("DELETE запрос: {url}")
    def delete(self, url, **kwargs):
        return super().delete(url, **kwargs)
