import importlib
import os
import pkgutil
from importlib import import_module

from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.api import routes
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.session import get_db
from app.middleware.request_id import RequestIDMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
from app.core.exception_registry import register_exception_handlers
import app.api.routes.login

app = FastAPI(title=settings.app_name)

##Logging trace
app.add_middleware(RequestIDMiddleware)

register_exception_handlers(app)

##
Instrumentator(
    should_group_status_codes=False,
    should_ignore_untemplated=True,
).instrument(app).expose(app)



for loader, name, is_pkg in pkgutil.iter_modules(routes.__path__):
    module = importlib.import_module(f"app.api.routes.{name}")
    if hasattr(module, "router"):
        app.include_router(module.router)

logger = setup_logging("INFO")

@app.get("/health")
async def health():
    logger.info("This is an info log")
    logger.error("This is an error log")
    logger.debug("This is a debug log")
    return {"status": "UP"}

@app.get("/db-test")
async def db_test(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text("SELECT 1 AS db_status"))
    row = result.fetchone()
    return {
        "db_connected": True,
        "result": row.db_status
    }


