from loan_workflow.models.state import LoanApplicationState

def route_after_validation(state: LoanApplicationState) -> str:
    if state["workflow_status"] == "REQUEST_VALIDATED":
        return "retrieve_application"

    return "record_failure"

def route_after_application_retrieval(state: LoanApplicationState) -> str:
    if state["error"] is None:
        return "create_document_check_cycle"

    return "record_failure"

def route_after_requirements_retrieval(state: LoanApplicationState) -> str:
    if state.get("error") is None:
        return "retrieve_submitted_documents"

    return "record_failure"


def route_after_submitted_documents_retrieval(state: LoanApplicationState) -> str:
    if state.get("error") is None:
        return "verify_documents"

    return "record_failure"

def route_after_document_verification(state: LoanApplicationState) -> str:
    if state.get("error") is not None:
        return "record_failure"

    if state["workflow_status"] == "DOCUMENTS_COMPLETE":
        return "update_application_status"

    if state["workflow_status"] == "DOCUMENTS_INCOMPLETE":
        return "draft_followup"

    return "record_failure"

def route_after_approval(state: LoanApplicationState) -> str:
    if state["workflow_status"] == "APPROVED":
        return "persist_approval_decision"

    if state["workflow_status"] == "REJECTED":
        return "persist_approval_decision"

    return "record_failure"

def route_after_notification(state: LoanApplicationState) -> str:
    if state["workflow_status"] == "NOTIFICATION_SENT":
        return "update_application_status"

    return "record_failure"