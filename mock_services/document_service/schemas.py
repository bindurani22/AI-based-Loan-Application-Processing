from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID
from typing import Literal
from datetime import datetime


class DocumentRequirementResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    loan_id: UUID
    document_type: str
    is_mandatory: bool= Field(validation_alias="mandatory")


class SubmittedDocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    document_id: UUID
    application_id: UUID
    document_reference: str
    document_type: str
    verification_status: str
    submitted_at: datetime
    
