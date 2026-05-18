from datetime import datetime
from typing import Annotated

from sqlalchemy import TIMESTAMP, Integer, func
from sqlalchemy.ext.asyncio import (
    AsyncAttrs,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column

from core.config import settings

engine = create_async_engine(settings.database_url)

async_session_maker = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False, autoflush=False
)


int_pk = Annotated[int, mapped_column(Integer, primary_key=True, autoincrement="auto")]
created_at = Annotated[datetime, mapped_column(TIMESTAMP, server_default=func.now())]
updated_at = Annotated[
    datetime, mapped_column(TIMESTAMP, server_default=func.now(), onupdate=datetime.now)
]


class Base(AsyncAttrs, DeclarativeBase):
    __abstract__ = True

    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"

    def __repr__(self):
        attrs = self.__dict__
        return f"{self.__class__.__name__}({', '.join(f'{k}={v}' for k, v in attrs.items())})"
