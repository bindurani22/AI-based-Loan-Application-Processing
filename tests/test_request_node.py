from src.loan_workflow.nodes.request_nodes import understand_request

state = {
    "request": "Please check the documents for loan application LA-1001"
}

result = understand_request(state)
print("Node output:", result)