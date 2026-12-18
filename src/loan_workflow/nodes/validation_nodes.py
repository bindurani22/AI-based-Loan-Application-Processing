import re
from loan_workflow.models.state import LoanApplicationState

def validate_request(state: LoanApplicationState) -> dict:

    if state["request_intent"] != "DOCUMENT_CHECK":
        return {
            "workflow_status": "UNSUPPORTED_REQUEST",
            "error": "Only document-check requests are supported."
        }

    request = state["request"]

    match = re.search(
        r"\bLA-\d+\b",
        request,
        re.IGNORECASE
    )

    if not match:
        return {
            "workflow_status": "VALIDATION_FAILED",
            "error": "A valid loan application ID is required."
        }
    return {
        "application_id": match.group(0).upper(),
        "workflow_status": "REQUEST_VALIDATED",
        "error": None
    }
