from fastapi import APIRouter, HTTPException

from api.schemas import FetchingPeople, PeopleCreate, PeopleRead, PeoplesPagination
from core.deps import PeopleServiceDep
from exceptionse import ConflictError

router = APIRouter(prefix="/peoples", tags=["Peoples"])


@router.get("/")
async def get_peoples(
    people_service: PeopleServiceDep,
) -> list[PeopleRead]:
    return await people_service.get_peoples()


@router.get("/paginated")
async def get_peoples_paginated(
    people_service: PeopleServiceDep,
    cursor: str | None = None,
    limit: int = 10,
) -> PeoplesPagination:
    peoples = await people_service.get_peoples_paginated(cursor, limit)
    return peoples


@router.post("/")
async def create_people(
    people_service: PeopleServiceDep, peoples_in: list[PeopleCreate]
) -> list[PeopleRead]:
    try:
        return await people_service.create_peoples(peoples_in)
    except ConflictError:
        raise HTTPException(status_code=409, detail="People already exists")


@router.post("/fetch")
async def fetch_peoples(
    people_service: PeopleServiceDep, body: FetchingPeople
) -> list[PeopleRead]:
    return await people_service.fetch_save_peoples(body.count)


@router.get("/random")
async def get_random_people(people_service: PeopleServiceDep) -> PeopleRead:
    people = await people_service.get_random_people()
    if not people:
        raise HTTPException(status_code=404, detail="People not found")
    return people


@router.get("/{people_id}")
async def get_people_by_id(
    people_service: PeopleServiceDep, people_id: int
) -> PeopleRead:
    people = await people_service.get_people_by_id(people_id)
    if not people:
        raise HTTPException(status_code=404, detail="People not found")
    return people
