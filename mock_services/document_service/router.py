from fastapi import APIRouter, HTTPException, status, Depends   
from sqlalchemy.orm import Session
from typing import List

from mock_services.database.dependencies import get_db

from mock_services.document_service import repository
from mock_services.document_service.schemas import (
    DocumentRequirementResponse,
    SubmittedDocumentResponse    
)

router = APIRouter(tags=["Document Service"])

@router.get(
    "/loans/{loan_id}/document-requirements",
    response_model= list[DocumentRequirementResponse],
    status_code=status.HTTP_200_OK
)
async def get_document_requirements(
        loan_id: str,
        db: Session = Depends(get_db)
    ):


    documents = repository.get_document_requirements(
        db, 
        loan_id)

    if documents is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document requirements not found"
        )
    return documents

@router.get(
    "/applications/{application_id}/documents",
    response_model= List[SubmittedDocumentResponse],
)
async def get_submitted_documents(
        application_id: str,
        db: Session = Depends(get_db)):

    documents = repository.get_submitted_documents(
        db,
        application_id)

    if documents is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sumitted documents not found",
        )
    return documents




