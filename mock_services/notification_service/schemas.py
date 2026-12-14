from pydantic import BaseModel, Field

class NotificationRequest(BaseModel):
    application_id: str
    recipient_id: str
    message: str
    idempotency_key: str

class NotificationResponse(BaseModel):
    operation_id: str
    application_id: str
    idempotency_key: str
    status: str
    message: str
