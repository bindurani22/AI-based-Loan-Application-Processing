from loan_workflow.nodes.application_nodes_3 import retrieve_application

state = {
    "application_id": "00000000-0000-0000-0000-000000001002"
}

result = retrieve_application(state)

print("Node output:", result)