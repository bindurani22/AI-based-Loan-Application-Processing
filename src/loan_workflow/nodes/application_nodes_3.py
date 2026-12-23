import httpx

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.config.settings import settings

def retrieve_application(state: LoanApplicationState) -> dict:

    application_id = state["application_id"]

    url = f"{settings.mock_service_base_url}/applications/{application_id}"

    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()

        application = response.json()
        return {
            "application_details": {
                "customer_id": application["customer_id"],
                "loan_id": application["loan_id"],
                "application_status": application["application_status"],
            },
             "error": None,
        }

    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            error_message = f"Application {application_id} was not found."
        else:
            error_message = f"Loan service returned HTTP {exc.response.status_code}."

    except httpx.RequestError:
        error_message = "Unable to connect to the Loan Service."

    return {
        "workflow_status": "APPLICATION_RETRIEVAL_FAILED",
        "error": error_message,
    }


