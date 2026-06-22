from app.models.audit_logs import AuditLog
from app.models.agent_execution import AgentExecution

from app.repositories.audit_repository import (
    AuditRepository
)


class AuditService:

    @staticmethod
    def log(
        db,
        action,
        entity_type,
        entity_id,
        status="SUCCESS",
        user_id=None
    ):

        audit = AuditLog(
            user_id=user_id,
            action=action,
            entity_type=entity_type,
            entity_id=str(entity_id),
            status=status
        )

        return AuditRepository.save_audit(
            db,
            audit
        )

    @staticmethod
    def record_agent_execution(
        db,
        reconciliation_id,
        agent_name,
        status,
        duration_seconds
    ):

        execution = AgentExecution(
            reconciliation_id=
                reconciliation_id,

            agent_name=
                agent_name,

            status=
                status,

            duration_seconds=
                duration_seconds
        )

        return (
            AuditRepository
            .save_execution(
                db,
                execution
            )
        )