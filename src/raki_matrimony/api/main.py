"""Fastapi main entrypoint"""

from fastapi import FastAPI
from ..api.routes.identity import router
from .lifespan import lifespan

app = FastAPI(
    title="raki-matrimony",  
    summary="",
    description="",
    debug="",
    docs_url="/docs",
    lifespan=lifespan,
    root_path="/raki-matrimony-api"
)

app.include_router(router)