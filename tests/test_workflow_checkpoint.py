from loan_workflow.database.checkpointer import get_checkpointer
from loan_workflow.graph.workflow import build_workflow


def test_workflow_checkpoint():

    with get_checkpointer() as checkpointer:

        graph = build_workflow(checkpointer=checkpointer)

        config = {
            "configurable": {
                "thread_id": "loan-app-LA-1002"
            }
        }

        initial_state = {
            "request": "Please check the documents for loan application LA-1001."
        }

        result = graph.invoke(initial_state, config=config)

        print("\n========== WORKFLOW RESULT ==========")

        for key, value in result.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    test_workflow_checkpoint()