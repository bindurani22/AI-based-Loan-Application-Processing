import httpx

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.config.settings import settings

def retrieve_requirements(state: LoanApplicationState) -> dict:

    loan_id = state["application_details"]["loan_id"]

    url = (
            f"{settings.mock_service_base_url}"
            f"/loans/{loan_id}/document-requirements"
    )

    try:
            response = httpx.get(url, timeout=10)
            response.raise_for_status()
    
            requirements = response.json()

            #print("required documents:",requirements)
            required_documents = [
                item["document_type"]
                for item in requirements
                if item["is_mandatory"]
        ]

            return {
            "required_documents": required_documents,
            "error": None,
        }
    
    except httpx.HTTPStatusError as exc:
        error_message = (
            f"Document Service returned HTTP "
            f"{exc.response.status_code} while retrieving requirements."
        )

    except httpx.RequestError:
            error_message = "Unable to connect to the Document Service."
    
    return {
        "workflow_status": "REQUIREMENTS_RETRIEVAL_FAILED",
        "error": error_message,
}


def retrieve_submitted_documents(state: LoanApplicationState) -> dict:

    application_id = state["application_id"]
    url = (
        f"{settings.mock_service_base_url}"
        f"/applications/{application_id}/documents"
    )

    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()

        documents = response.json()

        print("in submitted docs::", documents)

        submitted_documents = []
        document_checks = []

        for document in documents:
            document_type = document["document_type"]
            verification_status = document["verification_status"]

            submitted_documents.append(document_type)

            document_checks.append({
                "document_type": document_type,
                "submitted": True,
                "verification_status": verification_status,
                "remarks": document.get("remarks", ""),
            })

        # print("-----In retrieve_submitted_documents--------")
        # print("Submitted Documents:",submitted_documents)
        # print("Document Checks:",document_checks)
        # print("-----Exiting retrieve_submitted_documents--------")

        return {
            "submitted_documents": submitted_documents,
            "document_checks": document_checks,
            "error": None,
        }

    except httpx.HTTPStatusError as exc:
        error_message = (
            f"Document Service returned HTTP "
            f"{exc.response.status_code} while retrieving submitted documents."
        )

    except httpx.RequestError:
        error_message = "Unable to connect to the Document Service."

    return {
        "workflow_status": "DOCUMENT_RETRIEVAL_FAILED",
        "error": error_message,
    }



