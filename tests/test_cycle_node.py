from loan_workflow.nodes.cycle_nodes import (
   update_document_check_cycle, create_document_check_cycle
)

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",
}

result = create_document_check_cycle(state)

print(result)

state = {
    "cycle_id": "c1000000-0000-4000-8000-000000000001",
    "missing_documents": ["SALARY_SLIPS"],
    "invalid_documents": [],
    "workflow_status": "DOCUMENTS_INCOMPLETE",
}


result = update_document_check_cycle(state)
print(result)