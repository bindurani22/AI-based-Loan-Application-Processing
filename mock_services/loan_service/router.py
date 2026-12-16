from fastapi import APIRouter, HTTPException, status
from fastapi import Depends
from sqlalchemy.orm import Session

from mock_services.loan_service.schemas import(
    LoanApplicationResponse,
    LoanApplicationStatusUpdate,
    LoanApplicationStatusResponse,
)

from mock_services.loan_service import repository
from mock_services.database.dependencies import get_db

router = APIRouter(
    prefix = "/applications",
    tags = ["Loan Application"],
   responses = {
        status.HTTP_404_NOT_FOUND: {
            "description": "Not Found"
        }
    }
)

@router.get(
    "/applications/{application_id}",
    response_model=LoanApplicationResponse,
    status_code=status.HTTP_200_OK,
)
async def get_loan_application(
            application_id: str,
            db: Session = Depends(get_db),
    ):

    application = repository.get_application(db, application_id)

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan Application not found",
        )
    return application


@router.patch(
    "/{application_id}/status",
    response_model=LoanApplicationStatusResponse,
    status_code=status.HTTP_200_OK,
)
async def update_application_status(
        application_id: str, 
        request: LoanApplicationStatusUpdate,
        db: Session = Depends(get_db)
        ):

    application = repository.update_application_status(
        db,
        application_id, 
        request.application_status,
    )

    if application is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Loan Application not found",
        )
    return application


