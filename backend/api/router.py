from fastapi import APIRouter
from api import people

api_router = APIRouter()
api_router.include_router(people.router)
