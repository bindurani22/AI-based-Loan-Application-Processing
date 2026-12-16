import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class LoanApplication(Base):    
    __tablename__ = "loan_applications"

    application_id : Mapped[str] = mapped_column(
        String(50),
        primary_key=True,
    )

    customer_id : Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    loan_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("banking.loan_products.loan_id"),
        nullable=False,
    )

    application_status : Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at :  Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

