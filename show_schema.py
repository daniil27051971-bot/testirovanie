
import json

from api_testing.models.pet import Pet


def main():
    schema = Pet.model_json_schema(by_alias=True)

    print("JSON Schema модели Pet:")
    print(json.dumps(schema, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
