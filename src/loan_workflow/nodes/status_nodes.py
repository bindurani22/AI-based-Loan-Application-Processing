import httpx

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.config.settings import settings

def update_application_status(state: LoanApplicationState) -> dict:

    if state["notification_details"]["notification_status"] != "SENT":
        return {
            "workflow_status": "STATUS_UPDATE_BLOCKED",
            "error": "Application status cannot be updated because notification was not sent successfully.",
        }

    application_id = state["application_id"]

    payload = {
        "application_status": "PENDING_DOCUMENTS"
    }

    url = (
        f"{settings.mock_service_base_url}"
        f"/applications/{application_id}/status"
    )

    try:
        response = httpx.patch(url, json=payload,timeout=10,)
        response.raise_for_status()

        result = response.json()

        return {
            "application_details": {
                **state["application_details"],
                "application_status": result["application_status"],
            },
            "workflow_status": "COMPLETED",
            "error": None,
        }

    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            error_message = f"Application {application_id} was not found."
        else:
            error_message = (
                f"Loan Service returned HTTP {exc.response.status_code} "
                "while updating application status."
            )

    except httpx.RequestError:
        error_message = "Unable to connect to the Loan Service."

    except (KeyError, ValueError):
        error_message = "Invalid response received from Loan Service."

    return {
        "workflow_status": "STATUS_UPDATE_FAILED",
        "error": error_message,
    }