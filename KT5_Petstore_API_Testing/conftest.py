
import pytest

from api_testing.clients.pets_client import PetsClient


@pytest.fixture(scope="class")
def class_pets_client():
    client = PetsClient()

    yield client

    client.close()


@pytest.fixture
def function_pet(class_pets_client):
    pet = class_pets_client.create_pet()

    yield pet

    response = class_pets_client.delete_pet(pet.id)

    if response.status_code not in (200, 404):
        print(
            f"Предупреждение: не удалось удалить питомца "
            f"{pet.id}. Статус: {response.status_code}"
        )
