from loan_workflow.nodes.validation_nodes_2 import validate_request

state = {
    "request": "Please check the documents for loan application LA-1001",
    "request_intent": "DOCUMENT_CHECK"
}

result = validate_request(state)
print("Test 1:", result)

# Test 2: Missing application ID
state = {
    "request": "Please check my loan documents",
    "request_intent": "DOCUMENT_CHECK"
}
result = validate_request(state)
print("Test 2:", result)

state = {
    "request": "What are the interest rates?",
    "request_intent": "OTHER"
}

result = validate_request(state)
print("Test 3:", result)