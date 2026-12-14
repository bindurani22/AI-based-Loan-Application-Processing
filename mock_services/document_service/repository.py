document_requirements = {
    "UUID-1001": [
        {
            "loan_id": "UUID-1001",
            "document_type": "IDENTITY_PROOF",
            "is_mandatory": True,
        },
        {
            "loan_id": "UUID-1001",
            "document_type": "ADDRESS_PROOF",
            "is_mandatory": True,
        },
        {
            "loan_id": "UUID-1001",
            "document_type": "SALARY_SLIPS",
            "is_mandatory": True,
        },
        {   
            "loan_id": "UUID-1001",
            "document_type": "BANK_STATEMENTS",
            "is_mandatory": True,
        },
    ]
}

submitted_documents = {
    "LA-1001": [
        {
            "application_id": "LA-1001",
            "document_type": "IDENTITY_PROOF",
            "verification_status": "VERIFIED",
        },
        {
             "application_id": "LA-1001",
            "document_type": "ADDRESS_PROOF",
            "verification_status": "VERIFIED",
        },
        {
             "application_id": "LA-1001",
            "document_type": "BANK_STATEMENTS",
            "verification_status": "PENDING",
        },
    ]
}

def get_document_requirements(loan_id: str):
    return document_requirements.get(loan_id)


def get_submitted_documents(application_id: str):
    return submitted_documents.get(application_id)
