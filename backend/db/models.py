from sqlalchemy import String

from db.database import Base, int_pk
from sqlalchemy.orm import Mapped, mapped_column


class People(Base):
    __tablename__ = "peoples"

    id: Mapped[int_pk]
    address: Mapped[str] = mapped_column(String)
    first_name: Mapped[str] = mapped_column(String, nullable=False)
    last_name: Mapped[str] = mapped_column(String, nullable=False)
    gender: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True)
    phone: Mapped[str] = mapped_column(String, unique=True)
