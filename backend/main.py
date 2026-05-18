import time
from contextlib import asynccontextmanager
from typing import Any

import uuid
from loguru import logger
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from api.router import api_router

from core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    from scripts.seed_peoples import run_seed

    await run_seed()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router=api_router, prefix="/api/v1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.all_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response | Any:
    request_id = str(uuid.uuid7())
    logger.info(f"Request started | ID: {request_id} | {request.method} {request.url}")

    start_time = time.perf_counter()
    response: Response = await call_next(request)
    process_time = (time.perf_counter() - start_time) * 1000

    logger.info(
        f"Request completed | ID: {request_id} "
        f"Status: {response.status_code} | Time {process_time:.2f}ms"
    )
    return response
