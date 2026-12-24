from langgraph.types import Command

from loan_workflow.database.checkpointer import get_checkpointer
from loan_workflow.graph.workflow import build_workflow

THREAD_ID = "loan-app-LA-1002"  # Use the exact ID from the previous test

config = {
    "configurable": {
        "thread_id": THREAD_ID
    }
}


def resume_loan_workflow():

    approval_response = {
        "decision": "APPROVED",
        "approver_id": "ADMIN-001",
        "comments": "Follow-up message reviewed and approved."
    }

    with get_checkpointer() as checkpointer:

        graph = build_workflow(checkpointer=checkpointer)

        # Inspect the existing checkpoint
        snapshot = graph.get_state(config)

        print("\n========== EXISTING WORKFLOW ==========")
        print("Thread ID:", THREAD_ID)
        print("Workflow status:", snapshot.values.get("workflow_status"))
        print("Pending nodes:", snapshot.next)

        if not snapshot.next:
            print("No pending workflow execution found.")
            return

        print("\nResuming workflow...")

        result = graph.invoke(
            Command(resume=approval_response),
            config=config,
        )

        print("\n========== RESUMED WORKFLOW RESULT ==========")
        print(result)

        final_snapshot = graph.get_state(config)

        print("\n========== FINAL WORKFLOW STATE ==========")
        print("Workflow status:", final_snapshot.values.get("workflow_status"))
        print("Next nodes:", final_snapshot.next)


if __name__ == "__main__":
    resume_loan_workflow()