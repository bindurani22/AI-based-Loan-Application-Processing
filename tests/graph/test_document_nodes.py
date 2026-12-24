from loan_workflow.nodes.document_nodes_5 import (
    retrieve_requirements,
    retrieve_submitted_documents,
)

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",
    "application_details": {
        "customer_id": "CUST-1001",
        "loan_id": "00000000-0000-0000-0000-000000001001",
        "application_status": "PENDING_DOCUMENTS",
    },
}

print("\n--- Document Requirements ---")

requirements_result = retrieve_requirements(state)

print(requirements_result)

print("\n--- Submitted Documents ---")

submitted_result = retrieve_submitted_documents(state)

print(submitted_result)
