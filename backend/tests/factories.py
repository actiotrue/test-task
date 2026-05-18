from polyfactory.factories.pydantic_factory import ModelFactory
from polyfactory.factories.sqlalchemy_factory import SQLAlchemyFactory, T

from api.schemas import PeopleCreate


class SchemaPeopleCreateFactory(ModelFactory[PeopleCreate]):
    pass


class BaseModelFactory(SQLAlchemyFactory[T]):
    __is_base_factory__ = True
    __set_relationships__ = True
    __randomize_collection_length__ = True
    __min_collection_length__ = 3
