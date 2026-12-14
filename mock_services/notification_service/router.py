from fastapi import APIRouter, HTTPException, status

from mock_services.notification_service import repository
from mock_services.notification_service.schemas import(
    NotificationRequest,
    NotificationResponse
)

router = APIRouter(
    prefix = "/notifications",
    tags = ["Notifications Service"],    
)

@router.post(
    "",
    response_model = NotificationResponse,
    status_code = status.HTTP_201_CREATED,
    summary = "Send a notification",
)
async def send_notification(
    notification: NotificationRequest
):
    result = repository.send_notification(
        notification.model_dump()
    )
    return result

