from langgraph.graph import StateGraph, START, END
from pprint import pprint
from loan_workflow.models.state import LoanApplicationState

from loan_workflow.nodes.request_nodes_1 import understand_request
from loan_workflow.nodes.validation_nodes_2 import validate_request
from loan_workflow.nodes.application_nodes_3 import retrieve_application
from loan_workflow.nodes.cycle_nodes_4 import create_document_check_cycle, update_document_check_cycle, update_cycle_after_approval
from loan_workflow.nodes.document_nodes_5 import retrieve_requirements, retrieve_submitted_documents
from loan_workflow.nodes.verification_nodes_6 import verify_documents
from loan_workflow.nodes.status_nodes_7 import update_application_status
from loan_workflow.nodes.message_nodes_8 import draft_followup
from loan_workflow.nodes.approval_nodes_9 import human_approval, record_approval_decision
from loan_workflow.nodes.approval_persistence_nodes_10 import persist_approval_decision
from loan_workflow.nodes.notification_nodes_11 import send_notification
from loan_workflow.nodes.audit_nodes_12 import record_failure, record_rejection

from loan_workflow.graph.routing import (
        route_after_validation,
        route_after_application_retrieval,
        route_after_requirements_retrieval,
        route_after_submitted_documents_retrieval,
        route_after_document_verification,
        route_after_approval,
        route_after_notification
)



def build_workflow(checkpointer=None):
    builder = StateGraph(LoanApplicationState)
    # Add graph nodes
    builder.add_node("understand_request_1", understand_request)
    builder.add_node("validate_request_2", validate_request)
    builder.add_node("retrieve_application_3", retrieve_application)
    builder.add_node("create_document_check_cycle_4", create_document_check_cycle)
    builder.add_node("retrieve_requirements_5", retrieve_requirements)
    builder.add_node("retrieve_submitted_documents_6", retrieve_submitted_documents)
    builder.add_node("verify_documents_7", verify_documents)
    builder.add_node("update_document_check_cycle_8", update_document_check_cycle)
    builder.add_node("update_application_status_9", update_application_status)
    builder.add_node("draft_followup_10", draft_followup)
    builder.add_node("human_approval_11", human_approval)
    builder.add_node("record_approval_decision_12", record_approval_decision)
    builder.add_node("persist_approval_decision_13", persist_approval_decision)
    builder.add_node("update_cycle_after_approval_14", update_cycle_after_approval)
    builder.add_node("send_notification_15", send_notification)
    builder.add_node("record_failure_16", record_failure)
    builder.add_node("record_rejection_17", record_rejection)

    
    # Add graph edges
    builder.add_edge(START, "understand_request_1")
    builder.add_edge("understand_request_1", "validate_request_2")

    builder.add_conditional_edges(
                    "validate_request_2", 
                     route_after_validation,
                     {
                        "retrieve_application": "retrieve_application_3",
                        "record_failure" : "record_failure_16"
                      
                      }
            )
    builder.add_conditional_edges(
                    "retrieve_application_3",
                    route_after_application_retrieval,
                    {
                        "create_document_check_cycle": "create_document_check_cycle_4",
                        "record_failure" : "record_failure_16"
                    }
            )
    

    builder.add_edge("create_document_check_cycle_4", "retrieve_requirements_5")

    builder.add_conditional_edges(
                    "retrieve_requirements_5", 
                    route_after_requirements_retrieval,
                    {
                        "retrieve_submitted_documents": "retrieve_submitted_documents_6",
                        "record_failure" : "record_failure_16"
                    }
            )
 

    builder.add_conditional_edges(
                    "retrieve_submitted_documents_6", 
                    route_after_submitted_documents_retrieval,
                   {
                       "verify_documents": "verify_documents_7",
                        "record_failure" : "record_failure_16"
                    }
            )

    builder.add_edge("verify_documents_7","update_document_check_cycle_8")
    
    builder.add_conditional_edges(
                    "update_document_check_cycle_8", 
                    route_after_document_verification,
                   {
                       "update_application_status": "update_application_status_9",
                        "draft_followup": "draft_followup_10",
                        "record_failure" : "record_failure_16"
                    }
            )

    # Human approval
    builder.add_edge("draft_followup_10", "human_approval_11")
    builder.add_edge("human_approval_11", "record_approval_decision_12")

    builder.add_conditional_edges(
        "record_approval_decision_12",
        route_after_approval,
        {
            "persist_approval_decision": "persist_approval_decision_13",
            "record_failure": "record_failure_16",
        },
    )

    builder.add_edge(
        "persist_approval_decision_13",
        "update_cycle_after_approval_14",
    )

    # Continue after approval or rejection
    builder.add_conditional_edges(
        "update_cycle_after_approval_14",
        lambda state: (
            "send_notification"
            if state["approval_details"]["approval_status"] == "APPROVED"
            else "record_rejection_17"
        ),
        {
            "send_notification": "send_notification_15",
            "record_rejection": "record_rejection_17",
        },
    )


      # Continue after notification
    builder.add_conditional_edges(
        "send_notification_15",
        route_after_notification,
        {
            "update_application_status": "update_application_status_9",
            "record_failure": "record_failure_16",
        },
    )

    builder.add_edge("update_application_status_9", END)
    builder.add_edge("record_failure_16", END)
    builder.add_edge("record_rejection_17", END)
   

    return builder.compile(checkpointer=checkpointer)


