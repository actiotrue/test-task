import asyncio

import httpx

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from api.schemas import PeopleCreate
from db.models import People
from db.database import async_session_maker
from loguru import logger

PEOPLES_DATA_URL = "https://api.randomdatatools.ru/?params=LastName,FirstName,Gender,Address,Phone,Email&count={count}"


async def check_if_data_exists(session: AsyncSession) -> bool:
    query = select(func.count(People.id))
    result = await session.execute(query)
    count = result.scalar()
    return count > 0


async def fetch_people_batch(client: httpx.AsyncClient, count: int) -> list[dict]:
    response = await client.get(PEOPLES_DATA_URL.format(count=count))
    return response.json()


async def save_people_batch(session: AsyncSession, people_data: list[dict]) -> None:
    people_create = [PeopleCreate.model_validate(p, by_alias=True) for p in people_data]
    people_dict = [p.model_dump(exclude_unset=True) for p in people_create]
    people_objs = [People(**item) for item in people_dict]
    session.add_all(people_objs)
    await session.commit()


async def run_seed() -> None:
    async with async_session_maker() as session:
        if await check_if_data_exists(session):
            logger.info("Данные уже существуют, пропускаем запись")
            return

    async with httpx.AsyncClient(timeout=10) as client:
        people_data = await fetch_people_batch(client, 1000)
        async with async_session_maker() as session:
            try:
                await save_people_batch(session, people_data)
            except Exception as e:
                logger.error(f"Ошибка при сохранении данных: {e}")
                raise
    logger.info("Загрузка начальных данных завершена")


if __name__ == "__main__":
    asyncio.run(run_seed())
