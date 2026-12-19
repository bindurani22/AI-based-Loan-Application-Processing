from loan_workflow.nodes.cycle_nodes import create_document_check_cycle

state = {
    "application_id": "00000000-0000-0000-0000-000000001002",
}

result = create_document_check_cycle(state)

print(result)