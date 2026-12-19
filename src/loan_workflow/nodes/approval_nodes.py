from typing import Literal

from langgraph.types import interrupt

from loan_workflow.models.state import LoanApplicationState

def human_approval(state: LoanApplicationState) -> dict:
    
    approval_response = interrupt({
         "type": "HUMAN_APPROVAL_REQUIRED",
        "application_id": state["application_id"],
        "missing_documents": state["missing_documents"],
        "invalid_documents": state["invalid_documents"],
        "pending_documents": state["pending_documents"],
        "followup_message": state["followup_message"],
        "instructions": (
            "Review the follow-up message and respond with "
            "APPROVED or REJECTED."
        ),
    })
    
    return {
        "approval_details": {
            "approval_status": approval_response["decision"],
            "approver_id": approval_response["approver_id"],
            "approved_datetime": None,
            "comments": approval_response.get("comments", ""),
        }
    }

def record_approval_decision(state: LoanApplicationState) -> dict:

    decision = state["approval_details"]["approval_status"]

    if decision == "APPROVED":
        return{
            "workflow_status" : "APPROVED"
        }

    if decision == "REJECTED":
        return{
            "workflow_status" : "REJECTED"
       }

    return {
        "workflow_status": "APPROVAL_FAILED",
        "error": f"Unexpected approval decision: {decision}"
    }