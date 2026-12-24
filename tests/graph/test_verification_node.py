from loan_workflow.nodes.verification_nodes_6 import verify_documents

# Test 1: LA-1001 - Missing salary slips and pending bank statements
state = {
    "required_documents": [
        "IDENTITY_PROOF",
        "ADDRESS_PROOF",
        "SALARY_SLIPS",
        "BANK_STATEMENTS",
    ],
    "document_checks": [
        {
            "document_type": "IDENTITY_PROOF",
            "submitted": True,
            "verification_status": "VERIFIED",
            "remarks": "",
        },
        {
            "document_type": "ADDRESS_PROOF",
            "submitted": True,
            "verification_status": "VERIFIED",
            "remarks": "",
        },
        {
            "document_type": "BANK_STATEMENTS",
            "submitted": True,
            "verification_status": "PENDING",
            "remarks": "",
        },
    ],
}

result = verify_documents(state)

print("\n--- Test 1: Incomplete Documents ---")
print(result)

# Test 2: All documents verified
state = {
    "required_documents": [
        "IDENTITY_PROOF",
        "ADDRESS_PROOF",
    ],
    "document_checks": [
        {
            "document_type": "IDENTITY_PROOF",
            "submitted": True,
            "verification_status": "VERIFIED",
            "remarks": "",
        },
        {
            "document_type": "ADDRESS_PROOF",
            "submitted": True,
            "verification_status": "VERIFIED",
            "remarks": "",
        },
    ],
}

result = verify_documents(state)

print("\n--- Test 2: Complete Documents ---")
print(result)

# Test 3: Invalid document
state = {
    "required_documents": ["IDENTITY_PROOF"],
    "document_checks": [
        {
            "document_type": "IDENTITY_PROOF",
            "submitted": True,
            "verification_status": "INVALID",
            "remarks": "Document expired",
        },
    ],
}

result = verify_documents(state)

print("\n--- Test 3: Invalid Document ---")
print(result)
