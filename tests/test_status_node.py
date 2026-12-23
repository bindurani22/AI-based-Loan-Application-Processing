
from loan_workflow.nodes.status_nodes_7 import update_application_status


state = {
    "application_id": "LA-1001",

    "application_details": {
        "customer_id": "CUST-1001",
        "loan_id": "00000000-0000-0000-0000-000000001001",
        "application_status": "DOCUMENT_VERIFICATION",
    },

    "notification_details": {
        "notification_status": "SENT",
        "idempotency_key": "LA-1001-DOC-CHECK-001-FOLLOWUP",
        "error_message": None,
    },
}

result = update_application_status(state)

print(result)
