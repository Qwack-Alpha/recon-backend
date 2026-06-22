from sqlalchemy.orm import Session

from app.models.audit_logs import AuditLog
from app.models.agent_execution import AgentExecution


class AuditRepository:

    @staticmethod
    def save_audit(
        db: Session,
        audit: AuditLog
    ):
        db.add(audit)
        db.commit()
        db.refresh(audit)
        return audit

    @staticmethod
    def save_execution(
        db: Session,
        execution: AgentExecution
    ):
        db.add(execution)
        db.commit()
        db.refresh(execution)
        return execution

    @staticmethod
    def get_audits(
        db: Session
    ):
        return (
            db.query(AuditLog)
            .order_by(
                AuditLog.created_at.desc()
            )
            .all()
        )

    @staticmethod
    def get_executions(
        db: Session
    ):
        return (
            db.query(AgentExecution)
            .order_by(
                AgentExecution.created_at.desc()
            )
            .all()
        )