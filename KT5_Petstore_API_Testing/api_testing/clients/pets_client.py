
import allure

from api_testing.clients.http_client import HTTPClient
from api_testing.models.pet import Pet


BASE_URL = "https://petstore.swagger.io/v2"


class PetsClient:
    def __init__(self):
        self.client = HTTPClient(
            base_url=BASE_URL,
            timeout=15.0,
        )

    def close(self):
        self.client.close()

    @allure.step("Создание питомца")
    def create_pet_api(self, pet: Pet):
        return self.client.post(
            "/pet",
            json=pet.model_dump(by_alias=True, mode="json"),
        )

    @allure.step("Получение питомца по ID: {pet_id}")
    def get_pet_api(self, pet_id: int):
        return self.client.get(f"/pet/{pet_id}")

    @allure.step("Обновление питомца")
    def update_pet_api(self, pet: Pet):
        return self.client.put(
            "/pet",
            json=pet.model_dump(by_alias=True, mode="json"),
        )

    @allure.step("Удаление питомца по ID: {pet_id}")
    def delete_pet_api(self, pet_id: int):
        return self.client.delete(f"/pet/{pet_id}")

    @allure.step("Поиск питомцев по статусу: {status}")
    def find_by_status_api(self, status: str):
        return self.client.get(
            "/pet/findByStatus",
            params={"status": status},
        )

    @allure.step("Создание питомца с возвратом Pydantic-модели")
    def create_pet(self, pet: Pet | None = None) -> Pet:
        pet = pet or Pet()
        response = self.create_pet_api(pet)
        response.raise_for_status()
        return Pet.model_validate(response.json())

    @allure.step("Удаление питомца")
    def delete_pet(self, pet_id: int):
        return self.delete_pet_api(pet_id)
