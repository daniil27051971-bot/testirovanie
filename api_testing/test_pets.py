
import allure
import pytest

from api_testing.models.pet import Pet, PetStatus, ApiResponse
from api_testing.utils.assertions import (
    assert_status_code,
    assert_pet_json_schema,
    assert_pet,
)


@allure.epic("Petstore API")
@allure.feature("Управление питомцами")
class TestPets:

    @allure.story("Создание питомца")
    @allure.title("Успешное создание нового питомца")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_pet(self, class_pets_client):
        pet = Pet()

        response = class_pets_client.create_pet_api(pet)

        assert_status_code(response, 200)
        assert_pet_json_schema(response.json())

        actual_pet = Pet.model_validate(response.json())
        assert_pet(actual_pet, pet)

        class_pets_client.delete_pet(pet.id)

    @allure.story("Получение питомца")
    @allure.title("Получение питомца по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_pet(self, class_pets_client, function_pet):
        response = class_pets_client.get_pet_api(function_pet.id)

        assert_status_code(response, 200)
        assert_pet_json_schema(response.json())

        actual_pet = Pet.model_validate(response.json())
        assert_pet(actual_pet, function_pet)

    @allure.story("Обновление питомца")
    @allure.title("Изменение имени и статуса питомца")
    @allure.severity(allure.severity_level.NORMAL)
    def test_update_pet(self, class_pets_client, function_pet):
        function_pet.name = "UpdatedPet"
        function_pet.status = PetStatus.sold

        response = class_pets_client.update_pet_api(function_pet)

        assert_status_code(response, 200)
        assert_pet_json_schema(response.json())

        actual_pet = Pet.model_validate(response.json())
        assert_pet(actual_pet, function_pet)

    @allure.story("Удаление питомца")
    @allure.title("Удаление питомца и проверка его отсутствия")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_pet(self, class_pets_client, function_pet):
        response = class_pets_client.delete_pet(function_pet.id)

        assert_status_code(response, 200)

        get_response = class_pets_client.get_pet_api(function_pet.id)
        assert_status_code(get_response, 404)

    @allure.story("Поиск питомцев")
    @allure.title("Поиск питомцев по статусу")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        "status",
        [
            PetStatus.available,
            PetStatus.pending,
            PetStatus.sold,
        ],
    )
    def test_find_by_status(self, class_pets_client, status):
        response = class_pets_client.find_by_status_api(status.value)

        assert_status_code(response, 200)

        pets = response.json()
        assert isinstance(pets, list)

        for pet_json in pets:
            assert_pet_json_schema(pet_json)

            actual_pet = Pet.model_validate(pet_json)
            assert actual_pet.status == status

    @allure.story("Негативные сценарии")
    @allure.title("Получение несуществующего питомца")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_nonexistent_pet(self, class_pets_client):
        nonexistent_id = 999999999999

        response = class_pets_client.get_pet_api(nonexistent_id)

        assert_status_code(response, 404)

        error = ApiResponse.model_validate(response.json())

        assert error.code == 1
        assert error.type == "error"
        assert error.message == "Pet not found"