from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Numeric,
    ForeignKey,
    Index
)

from app.database.database import Base


class SourceTransaction(Base):
    __tablename__ = "source_transactions"

    source_txn_id = Column(Integer, primary_key=True)

    file_id = Column(
        Integer,
        ForeignKey("uploaded_files.file_id"),
        nullable=False
    )

    source_system = Column(String(50), nullable=False)

    source_reference = Column(
        String(255),
        nullable=False
    )

    transaction_date = Column(Date)

    currency = Column(String(10))

    amount = Column(Numeric(18, 2))

    counterparty = Column(String(255))

    description = Column(String(1000))

    status = Column(String(50))

    __table_args__ = (
        Index(
            "idx_source_reference",
            "source_reference"
        ),
        Index(
            "idx_source_system",
            "source_system"
        ),
    )