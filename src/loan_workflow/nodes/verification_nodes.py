from loan_workflow.models.state import LoanApplicationState

def verify_documents(state: LoanApplicationState) -> dict:

    #print("state::", state)

    required_documents = state["required_documents"]


    document_checks = state["document_checks"]

 
    submitted_document_types = {
        document["document_type"]
        for document in document_checks
        if document["submitted"]
    }   

    missing_documents = [
            document_type
            for document_type in required_documents
            if document_type not in submitted_document_types
    ]    

    invalid_documents = [
        document["document_type"]
        for document in document_checks
        if document["verification_status"] == "INVALID"
    ]   

    pending_documents = [
        document["document_type"]
        for document in document_checks
        if document["verification_status"] == "PENDING"
    ]   

    if missing_documents or invalid_documents or pending_documents:
        workflow_status = "DOCUMENTS_INCOMPLETE"
    else:
        workflow_status = "DOCUMENTS_COMPLETE"

    return {
        "pending_documents": pending_documents,
        "missing_documents": missing_documents,
        "invalid_documents": invalid_documents,
        "workflow_status": workflow_status,
        "error": None,
    }

    


