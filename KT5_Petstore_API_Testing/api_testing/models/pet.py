
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

from api_testing.utils.fakers import (
    random_number,
    random_photo_urls,
    random_string,
)


class PetStatus(str, Enum):
    available = "available"
    pending = "pending"
    sold = "sold"


class Category(BaseModel):
    id: int = Field(default_factory=random_number)
    name: str = Field(default_factory=random_string)


class Tag(BaseModel):
    id: int = Field(default_factory=random_number)
    name: str = Field(default_factory=random_string)


class Pet(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_number)
    category: Category = Field(default_factory=Category)
    name: str = Field(default_factory=random_string)
    photo_urls: list[str] = Field(
        default_factory=random_photo_urls,
        alias="photoUrls",
    )
    tags: list[Tag] = Field(default_factory=list)
    status: PetStatus = PetStatus.available


class ApiResponse(BaseModel):
    code: int
    type: str
    message: str
