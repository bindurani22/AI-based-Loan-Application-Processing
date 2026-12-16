import uuid
from datetime import datetime
from sqlalchemy import (
    String, 
    Integer, 
    DateTime, 
    ForeignKey, 
    UniqueConstraint,
    func
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class DocumentCheckCycle(Base):
    __tablename__ = "document_check_cycles"

    __table_args__ = (
        UniqueConstraint(
            "application_id",
            "cycle_version",
            name="uq_document_check_cycles_application_version",
        ),
    )

    cycle_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    application_id: Mapped[str] = mapped_column(
        ForeignKey("banking.loan_applications.application_id"),
        nullable=False,
    )

    cycle_version: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    thread_id: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    cycle_status: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    missing_documents: Mapped[list] = mapped_column(
        JSONB,
        nullable=False,
        default=list,
    )

    invalid_documents: Mapped[list] = mapped_column(
        JSONB,
        nullable=False,
        default=list,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )