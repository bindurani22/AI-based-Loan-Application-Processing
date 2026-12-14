from pydantic import BaseModel
from typing import Literal

class DocumentRequirementResponse(BaseModel):
    loan_id: str
    document_type: str
    is_mandatory: bool


class SubmittedDocumentResponse(BaseModel):
    application_id: str
    document_type: str
    verification_status: str
    
