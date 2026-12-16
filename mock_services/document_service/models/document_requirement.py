import uuid

from sqlalchemy import String, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class DocumentRequirement(Base):
    __tablename__ = "document_requirements"

    __table_args__ = (
        UniqueConstraint(
            "loan_id", 
            "document_type", 
            name="uq_document_requirements_loan_document",
        ),
    )

    requirement_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), 
        primary_key=True, 
        default=uuid.uuid4
    )

    loan_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("banking.loan_products.loan_id"), 
        nullable=False,
    )

    document_type: Mapped[str] = mapped_column(
        String(50), 
        nullable=False,
    )

    mandatory: Mapped[bool] = mapped_column(
        Boolean(), 
        nullable=False,
        default=False,

    )

