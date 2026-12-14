from uuid import uuid4

notifications = {}

def send_notification(notification_data: dict):

    idempotency_key = notification_data["idempotency_key"]

    # Check whether this operation was already processed
    existing_notification = notifications.get(idempotency_key)
    
    if existing_notification is not None:
        return existing_notification

    # Create a new notification
    notification = {
        "operation_id": str(uuid4()),
        "application_id": notification_data["application_id"],
        "idempotency_key": idempotency_key,
        "status": "SENT",
        "message": notification_data["message"],
    }

    notifications[idempotency_key] = notification
    print(notifications)

    return notification

