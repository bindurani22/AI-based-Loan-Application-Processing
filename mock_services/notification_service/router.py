from fastapi import APIRouter, HTTPException, status
from fastapi import Depends
from sqlalchemy.orm import Session

from mock_services.database.dependencies import get_db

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
    notification_data: NotificationRequest,
    db: Session = Depends(get_db),
):
    result = repository.send_notification(
        db,
        notification_data.model_dump()
    )
    return result

