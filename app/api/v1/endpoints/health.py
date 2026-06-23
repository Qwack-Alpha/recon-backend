from fastapi import APIRouter
from sqlalchemy import text

from app.database.database import engine

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("")
def health():

    return {
        "application": "ReconSphere AI",
        "status": "running"
    }


@router.get("/database")
def database_health():

    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1")
            )

        return {
            "database": "connected"
        }

    except Exception as ex:

        return {
            "database": "failed",
            "error": str(ex)
        }