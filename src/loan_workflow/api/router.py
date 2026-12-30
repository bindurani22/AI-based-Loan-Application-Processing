import re

from fastapi import APIRouter, HTTPException, status

from langgraph.types import Command

from loan_workflow.api.schemas import(
    WorkflowStartRequest, WorkflowStartResponse,
    WorkflowStatusResponse,
    PendingApprovalResponse,
    ApprovalDecisionRequest, ApprovalDecisionResponse
)

from loan_workflow.database.checkpointer import get_checkpointer
from loan_workflow.graph.workflow import build_workflow

router = APIRouter(
    prefix="/workflows", 
    tags = ["Workflow"],
)

@router.post(
    "/document-check",
    response_model=WorkflowStartResponse,
    status_code=status.HTTP_200_OK
)
async def document_check(request_data: WorkflowStartRequest):
    match = re.search(
        r"\bLA-\d+\b",
        request_data.request,
        re.IGNORECASE
    )

    if not match:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A valid loan application ID is required.",
        )

    application_id = match.group(0).upper()
    thread_id = f"loan-app-{application_id}"

    config = {
        "configurable": {
            "thread_id":thread_id,
        }
    }
    initial_state = {
        "request": request_data.request,
    }

    try:
        with get_checkpointer() as checkpointer:

            graph =build_workflow(checkpointer = checkpointer)

            result = graph.invoke(
                initial_state,
                config=config,
            )
            snapshot = graph.get_state(config)
           
            return WorkflowStartResponse(
                thread_id=thread_id,
                application_id=application_id,
                workflow_status=result.get("workflow_status"),
                next_nodes=list(snapshot.next),
                message=(
                    "Workflow is waiting for human approval."
                    if snapshot.next
                    else "Workflow execution completed."
                ),
            )
    
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Workflow execution failed: {str(exc)}",
        ) from exc

@router.get(
    "/{thread_id}/status",
    response_model=WorkflowStatusResponse,
)
def workflow_status(thread_id: str):

    config = {
            "configurable": {
                "thread_id":thread_id,
            }
    }

    try:
        with get_checkpointer() as checkpointer:

            graph = build_workflow(checkpointer=checkpointer)

            snapshot = graph.get_state(config)

            if not snapshot.values:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"No workflow found for thread {thread_id}.",
                )
            return WorkflowStatusResponse(
                thread_id=thread_id,
                application_id=snapshot.values.get("application_id"),
                workflow_status=snapshot.values.get("workflow_status"),
                next_nodes=list(snapshot.next),
                message=snapshot.values
            )
    except HTTPException:
        raise 
    except Exception as exc:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unable to retrieve workflow status: {str(exc)}",
        ) from exc


@router.get(
    "/{thread_id}/approval",
    response_model=PendingApprovalResponse,
)

def get_pending_approval(thread_id: str):

    config = {
        "configurable": {
            "thread_id": thread_id,
        }
    }

    try:
        with get_checkpointer() as checkpointer:

            graph = build_workflow(checkpointer = checkpointer)

            snapshot = graph.get_state(config)
            print("snapshot", snapshot)

            #check whether the workflow exists
            if not snapshot.values:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    details=f"No workflow found for thread {thread_id}",
                )

            #check if workflow waiting for human approval
            if "human_approval_11" not in snapshot.next:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    details=f"No pending human approval found for this workflow",
                )

            state = snapshot.values

            return PendingApprovalResponse(
                application_id = state["application_id"],
                followup_message = state["followup_message"],
                missing_documents = state["missing_documents"],
                invalid_documents = state["invalid_documents"],
                pending_documents=state["pending_documents"],
                approval_status="PENDING",
            )
    except HTTPException:
        raise

    except Exception:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to retrieve pending approval.",
        )

@router.post(
    "/{thread_id}/approval",
    response_model = ApprovalDecisionResponse,
)

def submit_approval(
    thread_id: str,
    approval_data: ApprovalDecisionRequest,
):

    config= {
        "configurable": {
            "thread_id": thread_id,
        }
    }
    try:
        with get_checkpointer() as checkpointer:

            graph = build_workflow(checkpointer = checkpointer)

            # Retrieve existing workflow status
            snapshot = graph.get_state(config)

            if not snapshot.values:
                raise HTTPException(
                    status_code = status.HTTP_404_NOT_FOUND,
                    detail = f"No workflow found for thread_id {thread_id}.",
                )

            # Ensure workflow is waiting for human approval
            if "human_approval_11" not in snapshot.next:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Workflow is not waiting for human approval.",
                )

            result = graph.invoke(
                Command(
                    resume=approval_data.model_dump()
                ),
                config =config
            )

            snapshot = graph.get_state(config)

            print("\n========== POST-APPROVAL SNAPSHOT ==========")
            print("snapshot", snapshot)
            print("Workflow status:", snapshot.values.get("workflow_status"))
            print("application_status:", snapshot.values.get("application_details").get("application_status"))
            print("Next nodes:", snapshot.next)
            print("State error:", snapshot.values.get("error"))

            for task in snapshot.tasks:
                print("Task name:", task.name)
                print("Task error:", task.error)
                print("Task result:", task.result)

            print("============================================\n")


            return ApprovalDecisionResponse(
                thread_id = thread_id,
                workflow_status = result.get("workflow_status"),
                application_status = result.get("application_details", {}).get("application_status"),
                message = (
                    "Approval submitted and workflow execution completed."
                    if result.get("workflow_status") != "APPROVAL_FAILED"
                    else "Approval processing failed."
                ),
            )

    except HTTPException:
        import traceback
        traceback.print_exc()
        raise
    except Exception:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to submit approval decision.",
        )