from datetime import datetime

from pydantic import BaseModel, ConfigDict, AliasGenerator, Field
from pydantic.alias_generators import to_camel, to_pascal


class PeopleBase(BaseModel):
    first_name: str
    last_name: str
    phone: str
    email: str
    gender: str
    address: str

    model_config = ConfigDict(
        alias_generator=AliasGenerator(
            validation_alias=to_pascal, serialization_alias=to_camel
        ),
        populate_by_name=True,
    )


class PeopleRead(PeopleBase):
    id: int
    created_at: datetime
    updated_at: datetime


class PeopleCreate(PeopleBase):
    pass


class PeoplesPagination(BaseModel):
    items: list[PeopleRead]
    next_cursor: str | None

    model_config = ConfigDict(
        alias_generator=AliasGenerator(
            validation_alias=to_pascal, serialization_alias=to_camel
        ),
        populate_by_name=True,
    )


class FetchingPeople(BaseModel):
    count: int = Field(1, ge=1, le=1000)
