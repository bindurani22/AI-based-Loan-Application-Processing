from pydantic import BaseModel, ConfigDict
from typing import Literal

from uuid import UUID

class LoanApplicationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    application_id: str
    customer_id: str
    loan_id: UUID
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