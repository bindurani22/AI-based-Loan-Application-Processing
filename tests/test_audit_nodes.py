from loan_workflow.nodes.audit_nodes_12 import record_rejection

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",
    "cycle_id": "2515e9f1-ca2f-4cc2-b695-d954237c953d",
    "approval_details": {
        "approval_status": "REJECTED",
        "approver_id": "ADMIN-001",
        "comments": "Message requires revision.",
    },
}

result = record_rejection(state)

print(result)