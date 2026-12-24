from loan_workflow.database.checkpointer import get_checkpointer
from loan_workflow.graph.workflow import build_workflow

THREAD_ID = "loan-app-LA-1001"


def test_loan_workflow():

    config = {
        "configurable": {
            "thread_id": THREAD_ID
        }
    }

    initial_state = {
        "request": "Please check the documents for loan application LA-1001."
    }

    with get_checkpointer() as checkpointer:

        graph = build_workflow(checkpointer=checkpointer)

        print("\nStarting loan workflow...")

        result = graph.invoke(
            initial_state,
            config=config,
        )

        print("\n========== WORKFLOW RESULT ==========")
        print(result)

        snapshot = graph.get_state(config)

        print("\n========== WORKFLOW SNAPSHOT ==========")
        print("Thread ID:", snapshot.config["configurable"]["thread_id"])
        print("Workflow status:", snapshot.values.get("workflow_status"))
        print("Next nodes:", snapshot.next)

        if snapshot.next:
            print("\nWorkflow is waiting for further execution.")

        else:
            print("\nWorkflow execution completed.")


if __name__ == "__main__":
    test_loan_workflow()