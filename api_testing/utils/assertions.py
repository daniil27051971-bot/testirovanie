
import jsonschema

from api_testing.models.pet import Pet


def assert_status_code(response, expected_status: int):
    assert response.status_code == expected_status, (
        f"Ожидался статус {expected_status}, "
        f"получен {response.status_code}. "
        f"Ответ: {response.text}"
    )


def assert_pet_json_schema(pet_json: dict):
    schema = Pet.model_json_schema(by_alias=True)

    jsonschema.validate(
        instance=pet_json,
        schema=schema,
    )


def assert_pet(actual_pet: Pet, expected_pet: Pet):
    actual_data = actual_pet.model_dump(
        by_alias=True,
        mode="json",
    )

    expected_data = expected_pet.model_dump(
        by_alias=True,
        mode="json",
    )

    assert actual_data == expected_data, (
        f"Данные питомцев не совпадают.\n"
        f"Ожидалось: {expected_data}\n"
        f"Получено: {actual_data}"
    )
