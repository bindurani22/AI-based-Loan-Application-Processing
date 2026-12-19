from datetime import datetime
from typing import TypedDict, Literal

class ApplicationDetails(TypedDict):
    customer_id: str
    loan_id: str
    application_status: str

class DocumentCheck(TypedDict):
    document_type: str
    submitted: bool
    verification_status: Literal[
        "PENDING",
        "VERIFIED",
        "MISSING",
        "MISSING"
    ]
    remarks: str

class ApprovalDetails(TypedDict):
    approval_status: Literal[
        "NOT REQUIRED",
        "PENDING",
        "APPROVED",
        "REJECTED"
    ]
    approver_id: str
    approved_datatime: datetime| None
    comments: str

class NotificationDetails(TypedDict): 
    notification_status: Literal[
        "NOT REQUIRED",
        "PENDING",
        "SENT",
        "FAILED"
    ]
    idempotent_key: str
    error_message: str

class LoanApplicationState(TypedDict):
    # 1. Request Context
    request: str
    application_id: str
    request_intent: str

    # 2. Application context
    application_details: ApplicationDetails
    required_documents: list[str]
    submitted_docuemnts: list[str]

    # 3. Verification context
    document_checks: list[DocumentCheck]
    pending_documents: list[str]
    missing_documents: list[str]
    invalid_documents: list[str]


    # 4. Approval context 
    approval_details: ApprovalDetails

     # 5. Execution context
    notification_details: NotificationDetails
    workflow_status: str
    retry_counts: dict[str, int]

     # 6. Document Check Cycle Context
    cycle_id: str
    cycle_version: int

    followup_message: str

    # 7. Error context
    error: str | None

