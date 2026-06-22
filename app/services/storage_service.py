from app.core.config import settings


class StorageService:

    @staticmethod
    def upload_report(
        file_path: str,
        file_name: str
    ):

        if not settings.AZURE_STORAGE_CONNECTION_STRING:

            return {
                "storage_path": file_path,
                "provider": "LOCAL"
            }

        raise NotImplementedError(
            "Azure Blob Storage integration pending"
        )