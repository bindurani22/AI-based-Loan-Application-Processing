from loan_workflow.nodes.cycle_nodes_4 import (
   update_document_check_cycle, 
   create_document_check_cycle,
   update_cycle_after_approval
)

# state = {
#     "application_id": "00000000-0000-0000-0000-000000001002",
# }

# result = create_document_check_cycle(state)

# print("create_document_check_cycle",result)

# state = {
#     "cycle_id": "2515e9f1-ca2f-4cc2-b695-d954237c953d",
#     "missing_documents": ["SALARY_SLIPS"],
#     "invalid_documents": [],
#     "workflow_status": "DOCUMENTS_COMPLETE",
    
# }

# result = update_document_check_cycle(state)
# print("update_document_check_cycle",result)


state = {
    "cycle_id": "2515e9f1-ca2f-4cc2-b695-d954237c953d",
    "approval_details": {
        "approval_status": "APPROVED"
    }
}

result = update_cycle_after_approval(state)
print("update_cycle_after_approval",result)