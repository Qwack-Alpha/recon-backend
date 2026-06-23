from io import BytesIO

import pandas as pd

from sqlalchemy.orm import Session

from app.models.uploaded_files import UploadedFile
from app.models.source_transactions import SourceTransaction

from app.repositories.file_repository import (
    FileRepository
)

from app.repositories.transaction_repository import (
    TransactionRepository
)

from app.services.storage_service import (
    StorageService
)


class FileService:

    REQUIRED_COLUMNS = [
        "reference_number",
        "transaction_date",
        "currency",
        "amount",
        "counterparty",
        "description"
    ]

    @staticmethod
    def upload_file(
        db: Session,
        uploaded_by: int,
        source_type: str,
        file
    ):

        file_bytes = file.file.read()

        storage_result = (
            StorageService.upload_file(
                file_bytes=file_bytes,
                file_name=file.filename
            )
        )

        storage_path = (
            storage_result["storage_path"]
        )

        if file.filename.endswith(".csv"):

            df = pd.read_csv(
                BytesIO(file_bytes)
            )

        elif file.filename.endswith(".xlsx"):

            df = pd.read_excel(
                BytesIO(file_bytes)
            )

        else:

            raise Exception(
                "Unsupported file type"
            )

        missing_columns = [
            c
            for c in FileService.REQUIRED_COLUMNS
            if c not in df.columns
        ]

        if missing_columns:

            raise Exception(
                f"Missing columns: {missing_columns}"
            )

        df["transaction_date"] = pd.to_datetime(
            df["transaction_date"]
        )

        uploaded_file = UploadedFile(
            file_name=file.filename,
            source_type=source_type,
            storage_path=storage_path,
            status="SUCCESS",
            uploaded_by=uploaded_by,
            records_uploaded=len(df)
        )

        uploaded_file = (
            FileRepository.save(
                db,
                uploaded_file
            )
        )

        transactions = []

        for _, row in df.iterrows():

            txn = SourceTransaction(
                file_id=uploaded_file.file_id,
                source_system=source_type,
                source_reference=row[
                    "reference_number"
                ],
                transaction_date=row[
                    "transaction_date"
                ].date(),
                currency=row[
                    "currency"
                ],
                amount=row[
                    "amount"
                ],
                counterparty=row[
                    "counterparty"
                ],
                description=row[
                    "description"
                ],
                status="UPLOADED"
            )

            transactions.append(
                txn
            )

        TransactionRepository.save_all(
            db,
            transactions
        )

        return uploaded_file