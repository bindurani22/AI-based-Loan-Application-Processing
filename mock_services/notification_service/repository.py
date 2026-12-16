from uuid import uuid4
from sqlalchemy import select
from sqlalchemy.orm import Session

from mock_services.workflow.models.notification_operation import (
    NotificationOperation,
)

def send_notification(db: Session, notification_data: dict):

    idempotency_key = notification_data["idempotency_key"]

    statement = select(NotificationOperation).where(
        NotificationOperation.idempotency_key == idempotency_key
    )

    # Check whether this operation was already processed
    existing_notification = db.scalar(statement)
    
    if existing_notification is not None:
        return {
            "operation_id": existing_notification.operation_id,
            "application_id": existing_notification.application_id,
            "idempotency_key": existing_notification.idempotency_key,
            "status": existing_notification.status,
            "message": notification_data["message"],
        }

    # Create a new notification
    notification = NotificationOperation(
        operation_id=str(uuid4()),
        application_id=notification_data["application_id"],
        idempotency_key=idempotency_key,
        cycle_id=notification_data["cycle_id"],
        status="SENT",
        recipient_reference=notification_data["recipient_id"],
    )

    db.add(notification)
    db.commit()
    db.refresh(notification)

    return {
        "operation_id": notification.operation_id,
        "application_id": notification.application_id,
        "idempotency_key": notification.idempotency_key,
        "status": notification.status,
        "message": notification_data["message"],
    }

