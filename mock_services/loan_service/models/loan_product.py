import uuid

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from mock_services.database.base import Base

class LoanProduct(Base):
    __tablename__ = "loan_products"

    loan_id : Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), 
        primary_key=True, 
        default=uuid.uuid4
    )
    
    loan_name : Mapped[str] = mapped_column(
        String(100), 
        nullable=False
    )

    loan_code : Mapped[str] = mapped_column(
        String(50), 
        unique=True, 
        nullable=False
    )


