from loguru import logger
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from api.schemas import PeopleCreate
from core.security import decode_cursor
from exceptionse import ConflictError
from db.models import People


class PeopleRepo:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[People]:
        query = select(People)
        records = await self.db.execute(query)
        peoples = list(records.scalars().all())
        logger.info(f"Get {len(peoples)} peoples")
        return peoples

    async def get_all_paginated(
        self, cursor: str | None, limit: int = 10
    ) -> list[People]:
        query = select(People).order_by(People.id).limit(limit + 1)
        if cursor:
            cursor_id = decode_cursor(cursor)
            if cursor_id:
                query = query.where(People.id > cursor_id)
        result = await self.db.execute(query)
        return list(result.scalars().all())

    async def get_by_id(self, id: int) -> People | None:
        query = select(People).where(People.id == id)
        people = await self.db.execute(query)
        return people.scalar_one_or_none()

    async def create_many(self, peoples: list[PeopleCreate]) -> list[People]:
        peoples_dict = [people.model_dump(exclude_unset=True) for people in peoples]
        values = [People(**item) for item in peoples_dict]
        try:
            self.db.add_all(values)
            await self.db.commit()
        except IntegrityError as e:
            logger.error(e)
            raise ConflictError("People with this data already exists")
        logger.info(f"Create {len(values)} peoples")
        return values

    async def get_random(self) -> People | None:
        query = select(People).order_by(func.random()).limit(1)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
