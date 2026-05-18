from repositiry.people import PeopleRepo
from services.people import PeopleService
from db.database import async_session_maker
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from httpx import AsyncClient
from fastapi import Depends


async def get_db():
    async with async_session_maker() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


DBSessionDep = Annotated[AsyncSession, Depends(get_db)]


async def get_client():
    async with AsyncClient(timeout=10) as client:
        yield client


ClientDep = Annotated[AsyncClient, Depends(get_client)]


async def get_people_service(db: DBSessionDep, client: ClientDep):
    return PeopleService(people_repo=PeopleRepo(db), client=client)


PeopleServiceDep = Annotated[PeopleService, Depends(get_people_service)]
