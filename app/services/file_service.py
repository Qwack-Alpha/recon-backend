import os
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


UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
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

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:
            buffer.write(
                file.file.read()
            )

        if file.filename.endswith(".csv"):
            df = pd.read_csv(
                file_path
            )

        elif file.filename.endswith(".xlsx"):
            df = pd.read_excel(
                file_path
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

        # Convert transaction_date column
        df["transaction_date"] = pd.to_datetime(
            df["transaction_date"]
        )

        uploaded_file = UploadedFile(
            file_name=file.filename,
            source_type=source_type,
            storage_path=file_path,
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