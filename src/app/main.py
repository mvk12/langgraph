import logging

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings, setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name)
app.include_router(router, prefix=settings.api_v1_prefix)

logger.info("FastAPI app initialized")
