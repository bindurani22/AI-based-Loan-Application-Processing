from langgraph.graph import StateGraph, START, END

from loan_workflow.models.state import LoanApplicationState

from loan_workflow.nodes.request_nodes import understand_request
from loan_workflow.nodes.validation_nodes import validate_request
from loan_workflow.nodes.application_nodes import retrieve_application
from loan_workflow.nodes.cycle_nodes import (
    create_document_check_cycle,
    update_document_check_cycle,
    update_cycle_after_approval,
)
from loan_workflow.nodes.document_nodes import (
    retrieve_requirements,
    retrieve_submitted_documents,
)
from loan_workflow.nodes.verification_nodes import verify_documents
from loan_workflow.nodes.message_nodes import draft_followup
from loan_workflow.nodes.approval_nodes import (
    human_approval,
    record_approval_decision,
)
from loan_workflow.nodes.approval_persistence_nodes import (
    persist_approval_decision,
)
from loan_workflow.nodes.notification_nodes import send_notification
from loan_workflow.nodes.status_nodes import update_application_status


def build_workflow():
    builder = StateGraph(LoanApplicationState)

    builder.add_node("understand_request", understand_request)
    builder.add_node("validate_request", validate_request)
    builder.add_node("retrieve_application", retrieve_application)

    builder.add_node("create_document_check_cycle", create_document_check_cycle)

    builder.add_node("retrieve_requirements", retrieve_requirements)
    builder.add_node("retrieve_submitted_documents", retrieve_submitted_documents)

    builder.add_node("verify_documents", verify_documents)
    builder.add_node("update_document_check_cycle", update_document_check_cycle)

    builder.add_node("draft_followup", draft_followup)
    builder.add_node("human_approval", human_approval)
    builder.add_node("record_approval_decision", record_approval_decision)

    builder.add_node("persist_approval_decision", persist_approval_decision)
    builder.add_node("update_cycle_after_approval", update_cycle_after_approval)

    builder.add_node("send_notification", send_notification)
    builder.add_node("update_application_status", update_application_status)

    return builder