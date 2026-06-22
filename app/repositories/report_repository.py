from sqlalchemy.orm import Session

from app.models.reports import Report


class ReportRepository:

    @staticmethod
    def save(
        db: Session,
        report: Report
    ):
        db.add(report)
        db.commit()
        db.refresh(report)
        return report

    @staticmethod
    def get_all(
        db: Session
    ):
        return (
            db.query(Report)
            .order_by(
                Report.generated_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        report_id: int
    ):
        return (
            db.query(Report)
            .filter(
                Report.report_id == report_id
            )
            .first()
        )