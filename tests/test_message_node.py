from loan_workflow.nodes.message_nodes_8 import draft_folllowup

state = {
    "application_id": "LA-1001",
    "missing_documents": ["SALARY_SLIPS"],
    "invalid_documents": [],
    "pending_documents": ["BANK_STATEMENTS"],
}

result = draft_folllowup(state)
print("\n--- Generated Follow-up Message ---")
print(result["followup_message"])