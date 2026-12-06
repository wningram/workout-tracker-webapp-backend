import sys
import logging

import uvicorn
from fastapi import FastAPI, APIRouter

_logger = None

app = FastAPI()
v1_router = APIRouter(prefix="/api/v1")


@v1_router.get(
    "/healthcheck",
    description="Reports whether service is healthy.",
)
def healthcheck():
    return {"status": "green"}


app.include_router(v1_router)


def configure_logging():
    global _logger

    logformat = "[%(asctime)s] %(levelname)s:%(name)s:%(message)s"
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format=logformat,
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    _logger = logging.getLogger(__name__)


def main():
    configure_logging()
    uvicorn.run(app=app, host="0.0.0.0", port=8000)
