from fastapi import APIRouter
from sqlalchemy import text

from app.core.config import settings
from app.database.database import engine

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
def health():

    return {
        "application": "ReconSphere AI",
        "status": "running"
    }


@router.get("/environment")
def environment_health():

    return {
        "agent_provider": settings.AGENT_PROVIDER,

        "database_url_configured": bool(
            settings.DATABASE_URL
        ),

        "jwt_secret_configured": bool(
            settings.JWT_SECRET
        ),

        "azure_openai_endpoint_configured": bool(
            settings.AZURE_OPENAI_ENDPOINT
        ),

        "azure_openai_key_configured": bool(
            settings.AZURE_OPENAI_KEY
        ),

        "azure_openai_deployment_configured": bool(
            settings.AZURE_OPENAI_DEPLOYMENT
        ),

        "azure_storage_configured": bool(
            settings.AZURE_STORAGE_CONNECTION_STRING
        ),

        "azure_sql_server_configured": bool(
            settings.AZURE_SQL_SERVER
        ),

        "azure_sql_database_configured": bool(
            settings.AZURE_SQL_DATABASE
        )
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


@router.get("/blob-test")
def blob_test():

    from app.services.storage_service import (
        StorageService
    )

    return (
        StorageService.upload_file(
            b"hello world",
            "test.txt"
        )
    )


@router.get("/full")
def full_health():

    database_status = "connected"

    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1")
            )

    except Exception as ex:

        database_status = f"failed : {str(ex)}"

    return {
        "application": "ReconSphere AI",
        "status": "running",

        "database": database_status,

        "database_url_type": (
            "sqlite"
            if settings.DATABASE_URL.startswith(
                "sqlite"
            )
            else "azure_sql"
        ),

        "database_url_preview": (
            settings.DATABASE_URL.split(":")[0]
            if settings.DATABASE_URL
            else "not_configured"
        ),

        "agent_provider": settings.AGENT_PROVIDER,

        "storage_configured": bool(
            settings.AZURE_STORAGE_CONNECTION_STRING
        ),

        "openai_configured": bool(
            settings.AZURE_OPENAI_ENDPOINT
        ),

        "azure_sql_server": (
            settings.AZURE_SQL_SERVER
            if settings.AZURE_SQL_SERVER
            else "not_configured"
        ),

        "azure_sql_database": (
            settings.AZURE_SQL_DATABASE
            if settings.AZURE_SQL_DATABASE
            else "not_configured"
        )
    }


# @router.get("/azure-sql")
# def azure_sql_health():

#     try:

#         from azure.identity import (
#             ManagedIdentityCredential
#         )

#         import pyodbc

#         credential = (
#             ManagedIdentityCredential()
#         )

#         token = credential.get_token(
#             "https://database.windows.net/.default"
#         )

#         conn_str = (
#             "Driver={ODBC Driver 18 for SQL Server};"
#             f"Server=tcp:{settings.AZURE_SQL_SERVER},1433;"
#             f"Database={settings.AZURE_SQL_DATABASE};"
#             "Encrypt=yes;"
#             "TrustServerCertificate=no;"
#         )

#         SQL_COPT_SS_ACCESS_TOKEN = 1256

#         token_bytes = token.token.encode(
#             "utf-16-le"
#         )

#         conn = pyodbc.connect(
#             conn_str,
#             attrs_before={
#                 SQL_COPT_SS_ACCESS_TOKEN:
#                     token_bytes
#             }
#         )

#         cursor = conn.cursor()

#         cursor.execute(
#             "SELECT DB_NAME()"
#         )

#         row = cursor.fetchone()

#         conn.close()

#         return {
#             "status": "connected",
#             "database": row[0]
#         }

#     except Exception as ex:

#         return {
#             "status": "failed",
#             "error": str(ex)
#         }

@router.get("/managed-identity-test")
def managed_identity_test():

    try:

        from azure.identity import (
            ManagedIdentityCredential
        )

        credential = (
            ManagedIdentityCredential()
        )

        token = credential.get_token(
            "https://database.windows.net/.default"
        )

        return {
            "status": "success",
            "token_length": len(token.token)
        }

    except Exception as ex:

        return {
            "status": "failed",
            "error": str(ex)
        }

@router.get("/pyodbc-test")
def pyodbc_test():

    try:

        import pyodbc

        return {
            "status": "pyodbc_import_ok"
        }

    except Exception as ex:

        return {
            "status": "failed",
            "error": str(ex)
        }

@router.get("/odbc-drivers")
def odbc_drivers():

    import pyodbc

    return {
        "drivers": pyodbc.drivers()
    }

@router.get("/azure-sql-test")
def azure_sql_test():

    try:

        from azure.identity import (
            ManagedIdentityCredential
        )

        import pyodbc
        import struct

        credential = (
            ManagedIdentityCredential()
        )

        token = credential.get_token(
            "https://database.windows.net/.default"
        )

        token_bytes = token.token.encode(
            "utf-16-le"
        )

        exptoken = struct.pack(
            f"<I{len(token_bytes)}s",
            len(token_bytes),
            token_bytes
        )

        SQL_COPT_SS_ACCESS_TOKEN = 1256

        conn_str = (
            "Driver={ODBC Driver 18 for SQL Server};"
            f"Server=tcp:{settings.AZURE_SQL_SERVER},1433;"
            f"Database={settings.AZURE_SQL_DATABASE};"
            "Encrypt=yes;"
            "TrustServerCertificate=no;"
        )

        conn = pyodbc.connect(
            conn_str,
            attrs_before={
                SQL_COPT_SS_ACCESS_TOKEN:
                    exptoken
            }
        )

        cursor = conn.cursor()

        cursor.execute(
            "SELECT DB_NAME()"
        )

        row = cursor.fetchone()

        conn.close()

        return {
            "status": "connected",
            "database": row[0]
        }

    except Exception as ex:

        return {
            "status": "failed",
            "error": str(ex)
        }