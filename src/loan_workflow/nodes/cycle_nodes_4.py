from sqlalchemy import func, select
from datetime import datetime, timezone

from mock_services.database.connection import SessionLocal
from mock_services.workflow.models.document_check_cycle import DocumentCheckCycle
import mock_services.loan_service.models.loan_application

from loan_workflow.models.state import LoanApplicationState

def create_document_check_cycle(state: LoanApplicationState) -> dict:

    application_id = state["application_id"]

    thread_id = f"loan-app-{application_id}"

    db = SessionLocal()

    try:
        # Find the latest cycle version for this application
        latest_version = db.scalar(
            select(func.max(DocumentCheckCycle.cycle_version))
            .where(
                DocumentCheckCycle.application_id == application_id
            )
        )

        cycle_version = (latest_version or 0) + 1
        cycle = DocumentCheckCycle(
            application_id=application_id,
            cycle_version=cycle_version,
            thread_id=thread_id,
            cycle_status="IN_PROGRESS",
            missing_documents=[],
            invalid_documents=[],
        )

        db.add(cycle)
        db.commit()
        db.refresh(cycle)
        return {
            "cycle_id": str(cycle.cycle_id),
            "cycle_version": cycle.cycle_version,
            "error": None,
        }

    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "CYCLE_CREATION_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()


def update_document_check_cycle(state: LoanApplicationState) -> dict:

    db = SessionLocal()

    try:
        cycle = db.get(
            DocumentCheckCycle,
            state["cycle_id"],
        )

        if cycle is None:
            return {
                "workflow_status": "CYCLE_NOT_FOUND",
                "error": f"Document check cycle {state['cycle_id']} was not found.",
            }

        cycle.missing_documents = state["missing_documents"]
        cycle.invalid_documents = state["invalid_documents"]

        if state["workflow_status"] == "DOCUMENTS_COMPLETE":
            cycle.cycle_status = "COMPLETED"
        else:
            cycle.cycle_status = "PENDING_DOCUMENTS"

        db.commit()

        return {
            "error": None,
        }

    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "CYCLE_UPDATE_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()

def update_cycle_after_approval(state: LoanApplicationState) -> dict:

    db = SessionLocal()

    try:
        cycle = db.get(
            DocumentCheckCycle,
            state["cycle_id"],
        )

        if cycle is None:
            return {
                "workflow_status": "CYCLE_NOT_FOUND",
                "error": f"Document check cycle {state['cycle_id']} was not found.",
            }

        decision = state["approval_details"]["approval_status"]
       # print("decision",decision)
        if decision == "APPROVED":            
            cycle.cycle_status = "FOLLOWUP_APPROVED"
        #    print("cycle_status",cycle.cycle_status)

        elif decision == "REJECTED":
            cycle.cycle_status = "REJECTED"

            # Rejected cycles are complete
            cycle.completed_at = datetime.now(timezone.utc)

        else:
            return {
                "workflow_status": "INVALID_APPROVAL_DECISION",
                "error": f"Unexpected approval decision: {decision}",
            }

        db.commit()

        return {"error": None}
    
    except Exception as exc:
        db.rollback()

        return {
            "workflow_status": "CYCLE_UPDATE_FAILED",
            "error": str(exc),
        }

    finally:
        db.close()

