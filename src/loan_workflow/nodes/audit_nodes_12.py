
from datetime import datetime, timezone
import uuid

from mock_services.database.connection import SessionLocal
from mock_services.workflow.models.workflow_audit import WorkflowAudit
from mock_services.workflow.models.document_check_cycle import DocumentCheckCycle

# Register the referenced application model in SQLAlchemy metadata
import mock_services.loan_service.models.loan_application

from loan_workflow.models.state import LoanApplicationState


def record_failure(state: LoanApplicationState) -> dict:

    db = SessionLocal()

    try:
        cycle_id = state.get("cycle_id")
        original_status = state.get("workflow_status", "UNKNOWN")
        error_message = state.get("error", "Unknown workflow failure.")

        # Audit records require a valid cycle_id because of the FK.
        # Failures before cycle creation cannot be persisted here.
        if cycle_id:
            cycle = db.get(
                DocumentCheckCycle,
                uuid.UUID(cycle_id),
            )

            if cycle:
                cycle.cycle_status = "FAILED"
                cycle.completed_at = datetime.now(timezone.utc)

                audit = WorkflowAudit(
                    application_id=state["application_id"],
                    cycle_id=cycle.cycle_id,
                    thread_id=cycle.thread_id,
                    event_type="WORKFLOW_FAILURE",
                    event_status="FAILED",
                    details={
                        "workflow_status": original_status,
                        "error": error_message,
                    },
                )

                db.add(audit)

        db.commit()

        return {
            "workflow_status": "FAILED",
            "error": error_message,
        }

    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "FAILURE_RECORDING_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()


def record_rejection(state: LoanApplicationState) -> dict:

    db = SessionLocal()

    try:
        cycle = db.get(
            DocumentCheckCycle,
            uuid.UUID(state["cycle_id"]),
        )

        if cycle is None:
            return {
                "workflow_status": "CYCLE_NOT_FOUND",
                "error": "Cannot record rejection: document check cycle not found.",
            }

        approval = state["approval_details"]

        audit = WorkflowAudit(
            application_id=state["application_id"],
            cycle_id=cycle.cycle_id,
            thread_id=cycle.thread_id,
            event_type="FOLLOWUP_REJECTED",
            event_status="REJECTED",
            details={
                "approver_id": approval["approver_id"],
                "comments": approval.get("comments", ""),
            },
        )

        db.add(audit)

        # Ensure rejection is reflected in the business cycle
        cycle.cycle_status = "REJECTED"
        cycle.completed_at = datetime.now(timezone.utc)

        db.commit()

        return {
            "workflow_status": "REJECTED",
            "error": None,
        }

    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "REJECTION_RECORDING_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()
