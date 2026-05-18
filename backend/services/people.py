from httpx import AsyncClient

from api.schemas import PeopleCreate, PeopleRead, PeoplesPagination
from core.security import encode_cursor
from repositiry.people import PeopleRepo

PEOPLES_DATA_URL = "https://api.randomdatatools.ru/?params=LastName,FirstName,Gender,Address,Phone,Email&count={count}"


class PeopleService:
    def __init__(self, people_repo: PeopleRepo, client: AsyncClient):
        self.people_repo = people_repo
        self.client = client

    async def get_peoples(
        self,
    ) -> list[PeopleRead]:
        peoples = await self.people_repo.get_all()
        return [
            PeopleRead.model_validate(people, from_attributes=True)
            for people in peoples
        ]

    async def get_people_by_id(self, id) -> PeopleRead | None:
        people = await self.people_repo.get_by_id(id)
        if not people:
            return None
        return PeopleRead.model_validate(people, from_attributes=True)

    async def get_peoples_paginated(
        self,
        cursor: str | None = None,
        limit: int = 10,
    ) -> PeoplesPagination:
        peoples = await self.people_repo.get_all_paginated(cursor, limit + 1)
        has_more = len(peoples) > limit
        if has_more:
            peoples = peoples[:limit]
        next_cursor = encode_cursor(peoples[-1].id) if peoples and has_more else None
        return PeoplesPagination(
            items=[
                PeopleRead.model_validate(people, from_attributes=True)
                for people in peoples
            ],
            next_cursor=next_cursor,
        )

    async def create_peoples(self, peoples_in: list[PeopleCreate]) -> list[PeopleRead]:
        peoples = await self.people_repo.create_many(peoples_in)
        return [
            PeopleRead.model_validate(people, from_attributes=True)
            for people in peoples
        ]

    async def fetch_save_peoples(self, count: int) -> list[PeopleRead]:
        response = await self.client.get(PEOPLES_DATA_URL.format(count=count))
        response.raise_for_status()
        peoples_data = response.json()
        if count == 1:
            new_peoples_data = []
            new_peoples_data.append(peoples_data)
            peoples_data = new_peoples_data
        peoples_in = [PeopleCreate.model_validate(people) for people in peoples_data]
        peoples = await self.people_repo.create_many(peoples_in)
        return peoples

    async def get_random_people(self) -> PeopleRead | None:
        people = await self.people_repo.get_random()
        if not people:
            return None
        return PeopleRead.model_validate(people, from_attributes=True)
