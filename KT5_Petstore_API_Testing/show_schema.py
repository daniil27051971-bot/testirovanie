from api_testing.models.pet import Pet

example = Pet(
    id=123,
    name="Шарик",
    photo_urls=["https://example.com/dog.jpg"],
    status="available"
)

print("Пример JSON объекта Pet:")
print(example.model_dump_json(indent=4, by_alias=True))

print("\nJSON Schema модели Pet:")
import json

print(json.dumps(
    Pet.model_json_schema(by_alias=True),
    indent=4,
    ensure_ascii=False
))