from uuid import UUID
from pydantic import BaseModel, Field

class NotificationRequest(BaseModel):
    application_id: UUID
    cycle_id: UUID
    recipient_id: str
    message: str
    idempotency_key: str

class NotificationResponse(BaseModel):
    operation_id: UUID
    application_id: str
    idempotency_key: str
    status: str
    message: str
