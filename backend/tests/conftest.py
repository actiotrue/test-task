from typing import AsyncGenerator

import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import StaticPool

from api.schemas import PeopleCreate
from db.database import Base
from services.people import PeopleService
from tests.factories import SchemaPeopleCreateFactory


@pytest_asyncio.fixture
async def engine() -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest_asyncio.fixture
async def session(engine) -> AsyncGenerator[AsyncSession, None]:
    async_session = async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session


@pytest.fixture
def people_service(session: AsyncSession) -> PeopleService:
    from repositiry.people import PeopleRepo

    return PeopleService(people_repo=PeopleRepo(session), client=AsyncClient())


@pytest_asyncio.fixture
async def people_service_with_client(session: AsyncSession) -> PeopleService:
    from repositiry.people import PeopleRepo

    return PeopleService(people_repo=PeopleRepo(session), client=AsyncClient())


@pytest.fixture(scope="function")
async def client(session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    from main import app
    from core.deps import get_db

    app.dependency_overrides[get_db] = lambda: session
    try:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def mock_peoples_api_response() -> list[dict]:
    return [
        {
            "FirstName": "Иван",
            "LastName": "Петров",
            "Phone": "+7-999-123-45-67",
            "Email": "ivan.petrov@example.com",
            "Gender": "Male",
            "Address": "г. Москва, ул. Ленина, д. 10",
        },
        {
            "FirstName": "Мария",
            "LastName": "Сидорова",
            "Phone": "+7-999-765-43-21",
            "Email": "maria.sidorova@example.com",
            "Gender": "Female",
            "Address": "г. Санкт-Петербург, Невский пр., д. 5",
        },
        {
            "FirstName": "Алексей",
            "LastName": "Козлов",
            "Phone": "+7-999-111-22-33",
            "Email": "alexey.kozlov@example.com",
            "Gender": "Male",
            "Address": "г. Екатеринбург, ул. Мира, д. 3",
        },
    ]


@pytest.fixture
def mock_peoples_api_url() -> str:
    return "https://api.randomdatatools.ru/"


@pytest.fixture
def people_in() -> PeopleCreate:
    return SchemaPeopleCreateFactory.build()


@pytest.fixture
def peoples_in() -> list[PeopleCreate]:
    return [SchemaPeopleCreateFactory.build() for _ in range(10)]
