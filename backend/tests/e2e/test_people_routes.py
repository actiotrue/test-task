import pytest
import respx
from httpx import AsyncClient, Response

from api.schemas import PeopleCreate


@pytest.mark.asyncio
async def test_get_peoples_empty(client: AsyncClient):
    response = await client.get("/api/v1/peoples/")
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_get_people_by_id(client: AsyncClient, peoples_in: list[PeopleCreate]):
    payload = [people.model_dump() for people in peoples_in]
    await client.post("/api/v1/peoples/", json=payload)

    response = await client.get("/api/v1/peoples/1")
    assert response.status_code == 200
    people = response.json()
    assert people["id"] == 1


@pytest.mark.asyncio
async def test_get_people_by_id_not_found(client: AsyncClient):
    response = await client.get("/api/v1/peoples/1")
    assert response.status_code == 404
    assert response.json()["detail"] == "People not found"


@pytest.mark.asyncio
async def test_create_peoples(client: AsyncClient, peoples_in: list[PeopleCreate]):
    payload = [people.model_dump() for people in peoples_in]
    response = await client.post("/api/v1/peoples/", json=payload)
    assert response.status_code == 200
    peoples = response.json()
    assert len(peoples) == len(peoples_in)


@pytest.mark.asyncio
async def test_get_peoples_after_creation(
    client: AsyncClient, peoples_in: list[PeopleCreate]
):
    payload = [people.model_dump() for people in peoples_in]
    await client.post("/api/v1/peoples/", json=payload)

    response = await client.get("/api/v1/peoples/")
    assert response.status_code == 200
    peoples = response.json()
    assert len(peoples) == len(peoples_in)


@pytest.mark.asyncio
async def test_create_peoples_conflict(client: AsyncClient, people_in: PeopleCreate):
    payload = [people_in.model_dump()]

    response1 = await client.post("/api/v1/peoples/", json=payload)
    assert response1.status_code == 200

    response2 = await client.post("/api/v1/peoples/", json=payload)
    assert response2.status_code == 409
    assert response2.json()["detail"] == "People already exists"


@pytest.mark.asyncio
async def test_fetch_peoples_success(
    client: AsyncClient,
    mock_peoples_api_response: list[dict],
    mock_peoples_api_url: str,
):
    with respx.mock:
        respx.get(url=mock_peoples_api_url).mock(
            Response(200, json=mock_peoples_api_response)
        )
        response = await client.post(
            "/api/v1/peoples/fetch", json={"count": len(mock_peoples_api_response)}
        )

    assert response.status_code == 200
    peoples = response.json()
    assert len(peoples) == len(mock_peoples_api_response)
    assert peoples[0]["firstName"] == mock_peoples_api_response[0]["FirstName"]
    assert peoples[0]["lastName"] == mock_peoples_api_response[0]["LastName"]
    assert peoples[0]["email"] == mock_peoples_api_response[0]["Email"]
    assert peoples[0]["phone"] == mock_peoples_api_response[0]["Phone"]
    assert peoples[0]["gender"] == mock_peoples_api_response[0]["Gender"]
    assert peoples[0]["address"] == mock_peoples_api_response[0]["Address"]


@pytest.mark.asyncio
async def test_fetch_peoples(
    client: AsyncClient,
    mock_peoples_api_response: list[dict],
    mock_peoples_api_url: str,
):
    with respx.mock:
        respx.get(url=mock_peoples_api_url).mock(
            Response(200, json=mock_peoples_api_response)
        )
        await client.post(
            "/api/v1/peoples/fetch", json={"count": len(mock_peoples_api_response)}
        )

    response = await client.get("/api/v1/peoples/")
    assert response.status_code == 200
    assert len(response.json()) == len(mock_peoples_api_response)


@pytest.mark.asyncio
async def test_get_peoples_paginated(
    client: AsyncClient, peoples_in: list[PeopleCreate]
):
    payload = [people.model_dump() for people in peoples_in]
    await client.post("/api/v1/peoples/", json=payload)

    response = await client.get("/api/v1/peoples/paginated?limit=2")
    assert response.status_code == 200
    result = response.json()
    assert len(result["items"]) == 2
    assert result["nextCursor"] is not None


@pytest.mark.asyncio
async def test_get_peoples_paginated_no_next_cursor(
    client: AsyncClient, peoples_in: list[PeopleCreate]
):
    payload = [people.model_dump() for people in peoples_in]
    await client.post("/api/v1/peoples/", json=payload)

    response = await client.get("/api/v1/peoples/paginated?limit=100")
    assert response.status_code == 200
    result = response.json()
    assert result["nextCursor"] is None


@pytest.mark.asyncio
async def test_get_random_people(client: AsyncClient, peoples_in: list[PeopleCreate]):
    payload = [people.model_dump() for people in peoples_in]
    await client.post("/api/v1/peoples/", json=payload)

    response = await client.get("/api/v1/peoples/random")
    assert response.status_code == 200
    people = response.json()
    assert "id" in people


@pytest.mark.asyncio
async def test_get_random_people_not_found(client: AsyncClient):
    response = await client.get("/api/v1/peoples/random")
    assert response.status_code == 404
    assert response.json()["detail"] == "People not found"
