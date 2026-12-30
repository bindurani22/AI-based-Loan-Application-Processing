from typing import Literal
from pydantic import BaseModel, Field

# Start Workflow request and Response schema
class WorkflowStartRequest(BaseModel):
    request: str = Field(
        min_length=1,
        description="Natural language request to initiate document verification."
    )

class WorkflowStartResponse(BaseModel):
    thread_id: str
    application_id: str
    workflow_status: str
    next_nodes: list[str]
    message: str

# Retieve workflow status response schema
class WorkflowStatusResponse(BaseModel):
    thread_id: str
    application_id: str|None = None
    workflow_status: str|None = None
    next_nodes: list[str]

#Retrieve pending approval response
class PendingApprovalResponse(BaseModel):
    application_id: str
    followup_message: str
    missing_documents: list[str]
    invalid_documents: list[str]
    pending_documents: list[str]
    approval_status: str = "PENDING"

# Submit approval or rejection
class ApprovalDecisionRequest(BaseModel):
    decision: Literal["APPROVED", "REJECTED"]
    approver_id: str
    comments: str|None = None

class ApprovalDecisionResponse(BaseModel):
    thread_id: str
    workflow_status: str
    application_status: str|None = None
    message: str