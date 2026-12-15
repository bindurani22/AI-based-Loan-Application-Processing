import uuid
from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    DateTime,
    ForeignKey,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class ApprovalHistory(Base):
    __tablename__ = "approval_history"

    approval_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    application_id: Mapped[str] = mapped_column(
        ForeignKey("banking.loan_applications.application_id"),
        nullable=False,
    )

    cycle_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("banking.document_check_cycles.cycle_id"),
        nullable=False,
    )

    approval_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    approver_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    comments: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    decision_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )