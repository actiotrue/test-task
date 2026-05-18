from httpx import Response
import pytest
import pytest_asyncio
import respx

from exceptionse import ConflictError
from tests.factories import BaseModelFactory
from db.models import People
from services.people import PeopleService
from sqlalchemy.ext.asyncio import AsyncSession

NUMBER_FACTORY_MODELS = 10


@pytest_asyncio.fixture
async def people_model(session: AsyncSession) -> People:
    BaseModelFactory.__async_session__ = session
    return await BaseModelFactory.create_factory(People).create_async()


@pytest_asyncio.fixture
async def people_models(session: AsyncSession) -> list[People]:
    BaseModelFactory.__async_session__ = session
    return await BaseModelFactory.create_factory(People).create_batch_async(
        NUMBER_FACTORY_MODELS
    )


@pytest.mark.asyncio
async def test_get_peoples(people_service: PeopleService):
    peoples = await people_service.get_peoples()
    assert len(peoples) == 0


@pytest.mark.asyncio
async def test_get_batch_peoples(
    people_service: PeopleService, people_models: list[People]
):
    peoples = await people_service.get_peoples()
    assert len(peoples) == len(people_models)


@pytest.mark.asyncio
async def test_get_people_by_id(people_service: PeopleService, people_model: People):
    people = await people_service.get_people_by_id(people_model.id)
    assert people.id == people_model.id
    assert people.address == people_model.address
    assert people.first_name == people_model.first_name
    assert people.last_name == people_model.last_name
    assert people.gender == people_model.gender
    assert people.email == people_model.email
    assert people.phone == people_model.phone


@pytest.mark.asyncio
async def test_get_people_by_id_not_found(people_service: PeopleService):
    people = await people_service.get_people_by_id(0)
    assert people is None


@pytest.mark.asyncio
async def test_create_people(people_service: PeopleService, peoples_in: People):
    peoples = await people_service.create_peoples(peoples_in)
    assert len(peoples) == len(peoples_in)


@pytest.mark.asyncio
async def test_create_peoples_conflict(
    people_service: PeopleService, peoples_in: People
):
    peoples = await people_service.create_peoples(peoples_in)
    assert len(peoples) == len(peoples_in)
    with pytest.raises(ConflictError):
        await people_service.create_peoples(peoples_in)


@pytest.mark.asyncio
async def test_fetch_save_peoples(
    people_service_with_client: PeopleService,
    mock_peoples_api_response: list[dict],
    mock_peoples_api_url: str,
):
    with respx.mock:
        respx.get(url=mock_peoples_api_url).mock(
            Response(200, json=mock_peoples_api_response)
        )
        result = await people_service_with_client.fetch_save_peoples(count=3)

    assert len(result) == len(mock_peoples_api_response)
    assert result[0].first_name == "Иван"
    assert result[0].email == "ivan.petrov@example.com"

    saved_peoples = await people_service_with_client.get_peoples()
    assert len(saved_peoples) == len(mock_peoples_api_response)


@pytest.mark.asyncio
async def test_fetch_save_peoples_saves_to_db(
    people_service_with_client: PeopleService,
    mock_peoples_api_response: list[dict],
    mock_peoples_api_url: str,
):
    with respx.mock:
        respx.get(url=mock_peoples_api_url).mock(
            Response(200, json=mock_peoples_api_response)
        )
        result = await people_service_with_client.fetch_save_peoples(count=3)

    fetched_peoples = await people_service_with_client.get_peoples()
    assert len(fetched_peoples) == len(result)
    assert fetched_peoples[0].first_name == result[0].first_name
    assert fetched_peoples[0].last_name == result[0].last_name
    assert fetched_peoples[0].phone == result[0].phone
    assert fetched_peoples[0].email == result[0].email
    assert fetched_peoples[0].gender == result[0].gender
    assert fetched_peoples[0].address == result[0].address


@pytest.mark.asyncio
async def test_get_peoples_paginated(
    people_service: PeopleService, people_models: list[People]
):
    result = await people_service.get_peoples_paginated(limit=3)
    assert len(result.items) == 3
    assert result.next_cursor is not None


@pytest.mark.asyncio
async def test_get_peoples_paginated_no_next_cursor(
    people_service: PeopleService, people_models: list[People]
):
    result = await people_service.get_peoples_paginated(limit=100)
    assert result.next_cursor is None


@pytest.mark.asyncio
async def test_get_peoples_paginated_with_cursor(
    people_service: PeopleService, people_models: list[People]
):
    first_page = await people_service.get_peoples_paginated(limit=3)
    second_page = await people_service.get_peoples_paginated(
        cursor=first_page.next_cursor, limit=3
    )
    assert len(second_page.items) <= 3


@pytest.mark.asyncio
async def test_get_random_people(people_service: PeopleService, people_model: People):
    people = await people_service.get_random_people()
    assert people is not None
    assert people.id == people_model.id


@pytest.mark.asyncio
async def test_get_random_people_not_found(people_service: PeopleService):
    people = await people_service.get_random_people()
    assert people is None
