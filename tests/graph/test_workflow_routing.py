from loan_workflow.graph.routing import (
    route_after_validation,
    route_after_document_verification,
    route_after_approval,
)

print(route_after_validation({
    "workflow_status": "REQUEST_VALIDATED"
}))

print(route_after_document_verification({
    "workflow_status": "DOCUMENTS_COMPLETE"
}))

print(route_after_approval({
    "workflow_status": "APPROVED"
}))

