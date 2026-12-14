from pydantic import BaseModel
from typing import Literal

class LoanApplicationResponse(BaseModel):
    application_id: str
    customer_id: str
    loan_id: str
    application_status: str


class LoanApplicationStatusUpdate(BaseModel):
    application_status: Literal[
        "DOCUMENT_VERIFICATION",
        "PENDING_DOCUMENTS",
        "READY_FOR_REVIEW",
        "COMPLETED",
        "REJECTED",        
    ]

class LoanApplicationStatusResponse(BaseModel):
    application_id: str
    application_status: str