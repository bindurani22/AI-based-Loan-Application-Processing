from sqlalchemy import select
from sqlalchemy.orm import Session

from mock_services.document_service.models.document_requirement import(
    DocumentRequirement,
)
from mock_services.document_service.models.submitted_document import(
    SubmittedDocument,
)

def get_document_requirements(db: Session, loan_id: str):
    statement = select(DocumentRequirement).where(
        DocumentRequirement.loan_id == loan_id
    )
    return db.scalars(statement).all()

def get_submitted_documents(db: Session, application_id: str):
    statement = select(SubmittedDocument).where(
        SubmittedDocument.application_id == application_id
    )
    return db.scalars(statement).all()

