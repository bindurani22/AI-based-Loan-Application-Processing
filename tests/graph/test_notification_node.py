from loan_workflow.nodes.notification_nodes_11 import send_notification

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",
    "cycle_id": "c1000000-0000-4000-8000-000000000001",
    "cycle_version": 1,

    "application_details": {
        "customer_id": "CUST-1001",
        "loan_id": "00000000-0000-0000-0000-000000001001",
        "application_status": "PENDING_DOCUMENTS",
    },

    "approval_details": {
        "approval_status": "APPROVED",
        "approver_id": "USER-001",
        "approved_datetime": None,
        "comments": "Approved for sending.",
    },
    "followup_message": (
        "Please submit your latest salary slips. "
        "Your bank statements are still under verification."
    ),
}

result = send_notification(state)

print("\n--- Notification Result ---")
print(result)