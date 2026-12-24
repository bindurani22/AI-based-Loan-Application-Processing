from loan_workflow.nodes.approval_persistence_nodes_10 import persist_approval_decision

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",

    # Replace with an existing cycle_id from banking.document_check_cycles
    "cycle_id": "c1000000-0000-4000-8000-000000000001",

    "approval_details": {
        "approval_status": "APPROVED",
        "approver_id": "USER-001",
        "approved_datetime": None,
        "comments": "Message reviewed and approved.",
    },
}

result = persist_approval_decision(state)

print("\n--- Approval Persistence Result ---")
print(result)