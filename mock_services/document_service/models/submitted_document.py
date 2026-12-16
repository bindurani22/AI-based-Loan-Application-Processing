import uuid
from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class SubmittedDocument(Base):
    __tablename__ = "submitted_documents"

    document_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), 
        primary_key=True, 
        default=uuid.uuid4
    )

    application_id: Mapped[str] = mapped_column(
        ForeignKey("banking.loan_applications.application_id"),
        nullable=False,
    )

    document_type: Mapped[str] = mapped_column(
        String(255), 
        nullable=False,
    )

    document_reference: Mapped[str] = mapped_column(
        String(255), 
        nullable=False,
    )

    verification_status: Mapped[str] = mapped_column(
        String(30), 
        nullable=False,
        default="PENDING",
    )

    submitted_at: Mapped[datetime] = mapped_column(
       DateTime(timezone=True), 
       server_default=func.now(),
        nullable=False,
    )

