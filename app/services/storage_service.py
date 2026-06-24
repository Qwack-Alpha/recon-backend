from datetime import datetime, timedelta

from azure.storage.blob import (
    BlobServiceClient,
    generate_blob_sas,
    BlobSasPermissions
)

from app.core.config import settings


class StorageService:

    CONTAINER_NAME = "uploads"
    REPORT_CONTAINER_NAME = "reports"

    @staticmethod
    def upload_file(
        file_bytes: bytes,
        file_name: str
    ):

        if not settings.AZURE_STORAGE_CONNECTION_STRING:

            raise Exception(
                "Azure Storage connection string missing"
            )

        blob_service_client = (
            BlobServiceClient
            .from_connection_string(
                settings.AZURE_STORAGE_CONNECTION_STRING
            )
        )

        container_client = (
            blob_service_client
            .get_container_client(
                StorageService.CONTAINER_NAME
            )
        )

        try:
            container_client.create_container()
        except Exception:
            pass

        blob_client = (
            container_client
            .get_blob_client(
                file_name
            )
        )

        blob_client.upload_blob(
            file_bytes,
            overwrite=True
        )

        return {
            "storage_path":
                blob_client.url,
            "provider":
                "AZURE_BLOB"
        }

    @staticmethod
    def upload_report(
        file_bytes: bytes,
        file_name: str
    ):

        if not settings.AZURE_STORAGE_CONNECTION_STRING:

            raise Exception(
                "Azure Storage connection string missing"
            )

        blob_service_client = (
            BlobServiceClient
            .from_connection_string(
                settings.AZURE_STORAGE_CONNECTION_STRING
            )
        )

        container_client = (
            blob_service_client
            .get_container_client(
                StorageService.REPORT_CONTAINER_NAME
            )
        )

        try:
            container_client.create_container()
        except Exception:
            pass

        blob_client = (
            container_client
            .get_blob_client(
                file_name
            )
        )

        blob_client.upload_blob(
            file_bytes,
            overwrite=True
        )

        return {
            "storage_path":
                blob_client.url,
            "provider":
                "AZURE_BLOB"
        }

    @staticmethod
    def generate_report_download_url(
        file_name: str
    ):

        blob_service_client = (
            BlobServiceClient
            .from_connection_string(
                settings.AZURE_STORAGE_CONNECTION_STRING
            )
        )

        account_name = (
            blob_service_client.account_name
        )

        credential = (
            blob_service_client.credential
        )

        sas_token = generate_blob_sas(
            account_name=
                account_name,

            container_name=
                StorageService.REPORT_CONTAINER_NAME,

            blob_name=
                file_name,

            account_key=
                credential.account_key,

            permission=
                BlobSasPermissions(
                    read=True
                ),

            expiry=
                datetime.utcnow()
                + timedelta(
                    minutes=10
                )
        )

        return (
            f"https://{account_name}"
            f".blob.core.windows.net/"
            f"{StorageService.REPORT_CONTAINER_NAME}/"
            f"{file_name}"
            f"?{sas_token}"
        )