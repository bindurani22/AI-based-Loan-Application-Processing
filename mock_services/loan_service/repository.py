#loan_applications = {
#    "LA-1001":{
#       "application_id": "LA-1001",
#       "customer_id": "CUST-1001",
#        "loan_id": "UUID-1001",
#       "application_status": "DOCUMENT_VERIFICATION",
#   }
#}

from sqlalchemy.orm import Session

from mock_services.loan_service.models.loan_application import LoanApplication


def get_application(db: Session, application_id: str):    
    return db.get(LoanApplication, application_id)


def update_application_status(
        db: Session,  
        application_id: str, 
        application_status: str
    ):

    application = db.get(LoanApplication, application_id)

    if application is None:
        return None

    application.application_status = application_status

    db.commit()
    db.refresh(application)

    return application

 