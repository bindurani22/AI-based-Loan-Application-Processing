import uuid

from mock_services.database.connection import SessionLocal
from mock_services.workflow.models.approval_history import ApprovalHistory
from mock_services.loan_service.models import LoanApplication
from mock_services.workflow.models.document_check_cycle import DocumentCheckCycle
from mock_services.workflow.models.approval_history import ApprovalHistory

from loan_workflow.models.state import LoanApplicationState


def persist_approval_decision(state: LoanApplicationState) -> dict:

    approval = state["approval_details"]
    decision = approval["approval_status"]

    if decision not in ("APPROVED", "REJECTED"):
        return {
            "workflow_status": "APPROVAL_FAILED",
            "error": f"Invalid approval decision: {decision}",
        }

    db = SessionLocal()

    try:
        approval_record = ApprovalHistory(
            application_id=state["application_id"],
            cycle_id=uuid.UUID(state["cycle_id"]),
            approval_status=decision,
            approver_id=approval["approver_id"],
            comments=approval.get("comments"),
        )
        db.add(approval_record)
        db.commit()
        db.refresh(approval_record)

        return {
            "approval_details": {
                **approval,
                "approved_datetime": approval_record.decision_timestamp,
            },
            "workflow_status": decision,
            "error": None,
        }
    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "APPROVAL_PERSISTENCE_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()