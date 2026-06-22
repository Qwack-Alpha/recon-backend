from sqlalchemy.orm import Session

from app.models.source_transactions import (
    SourceTransaction
)


class TransactionRepository:

    @staticmethod
    def save_all(
        db: Session,
        transactions: list
    ):
        db.add_all(
            transactions
        )

        db.commit()