from sqlalchemy import create_engine
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base
)

from azure.identity import (
    ManagedIdentityCredential
)

import struct

from app.core.config import (
    settings
)


SQL_COPT_SS_ACCESS_TOKEN = 1256


credential = (
    ManagedIdentityCredential()
)

token = credential.get_token(
    "https://database.windows.net/.default"
)

token_bytes = token.token.encode(
    "utf-16-le"
)

access_token = struct.pack(
    f"<I{len(token_bytes)}s",
    len(token_bytes),
    token_bytes
)


connection_string = (
    "mssql+pyodbc://@"
    f"{settings.AZURE_SQL_SERVER}/"
    f"{settings.AZURE_SQL_DATABASE}"
    "?driver=ODBC+Driver+18+for+SQL+Server"
)


engine = create_engine(
    connection_string,
    connect_args={
        "attrs_before": {
            SQL_COPT_SS_ACCESS_TOKEN:
                access_token
        }
    },
    pool_pre_ping=True
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()