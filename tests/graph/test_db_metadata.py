from mock_services.database.base import Base

from mock_services.loan_service.models.loan_product import LoanProduct
from mock_services.loan_service.models.loan_application import LoanApplication
from mock_services.document_service.models.document_requirement import DocumentRequirement
from mock_services.document_service.models.submitted_document import SubmittedDocument
from mock_services.workflow.models.document_check_cycle import DocumentCheckCycle
from mock_services.workflow.models.approval_history import ApprovalHistory
from mock_services.workflow.models.notification_operation import NotificationOperation
from mock_services.workflow.models.workflow_audit import WorkflowAudit

print("\n--- Registered Tables ---")

for table_name in Base.metadata.tables:
    print(table_name)