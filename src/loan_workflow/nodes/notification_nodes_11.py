import httpx

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.config.settings import settings

def send_notification(state: LoanApplicationState) -> dict:

    if state["approval_details"]["approval_status"] !="APPROVED":
        return {
            "workflow_status": "NOTIFICATION_BLOCKED",
            "error": "Notification cannot be sent without approval.",
        }

    application_id = state["application_id"]
    cycle_id = state["cycle_id"]

    idempotency_key = (
        f"{application_id}-DOC-CHECK-"
        f"{state['cycle_version']:03d}-FOLLOWUP"
    )

    payload = {
        "application_id": application_id,
        "cycle_id": cycle_id,
        "recipient_id": state["application_details"]["customer_id"],
        "message": state["followup_message"],
        "idempotency_key": idempotency_key,
    }


    url = f"{settings.mock_service_base_url}/notifications"

    try:
        response = httpx.post(url, json=payload, timeout=10)
        response.raise_for_status()

        result = response.json()

        return {
            "notification_details": {
                "notification_status": result["status"],
                "idempotency_key": result["idempotency_key"],
                "error_message": None,
            },
            "workflow_status": "NOTIFICATION_SENT",
            "error": None,
        }

    except httpx.HTTPStatusError as exc:
        print("Notification HTTP status:", exc.response.status_code)
        print("Notification response body:", exc.response.text)

        return {
        "workflow_status": "FAILED",
        "error": (
            f"Notification Service returned HTTP "
            f"{exc.response.status_code}: {exc.response.text}"
        ),
    }

    except httpx.RequestError:
        error_message = "Unable to connect to the Notification Service."

    except (KeyError, ValueError):
        error_message = "Invalid response received from Notification Service."

    return {
        "notification_details": {
            "notification_status": "FAILED",
            "idempotency_key": idempotency_key,
            "error_message": error_message,
        },
        "workflow_status": "NOTIFICATION_FAILED",
        "error": error_message,
    }
