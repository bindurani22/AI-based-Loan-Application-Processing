from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.types import Command

from loan_workflow.nodes.approval_nodes_9 import human_approval

from loan_workflow.database.checkpointer import get_checkpointer

class ApprovalTestState(TypedDict):
    application_id: str
    followup_message: str
    missing_documents: list[str]
    invalid_documents: list[str]
    pending_documents: list[str]
    approval_details: dict
    workflow_status: str


def prepare_approval(state: ApprovalTestState) -> dict:
    print("Preparing approval request...")

    return {
        "workflow_status": "WAITING_FOR_APPROVAL"
    }

def complete_workflow(state: ApprovalTestState) -> dict:
    print("Completing workflow...")
    return {
            "workflow_status": "COMPLETED"
        }

def build_test_graph(checkpointer):
    builder = StateGraph(ApprovalTestState)

    builder.add_node("prepare_approval", prepare_approval)
    builder.add_node("human_approval", human_approval)
    builder.add_node("complete_workflow", complete_workflow)

    builder.add_edge(START, "prepare_approval")
    builder.add_edge("prepare_approval", "human_approval")
    builder.add_edge("human_approval", "complete_workflow")
    builder.add_edge("complete_workflow", END)

    return builder.compile(checkpointer = checkpointer)


def test_interrupt():

    config = {
        "configurable": {
            "thread_id": "loan-app-LA-1001-approval-test"
        }
    }

    initial_state = {
    "application_id": "LA-1001",
    "followup_message": (
        "Please submit your latest salary slips. "
        "Your bank statements are still under verification."
    ),
    "missing_documents": ["SALARY_SLIPS"],
    "invalid_documents": [],
    "pending_documents": ["BANK_STATEMENTS"],
    "approval_details": {},
    "workflow_status": "STARTED",
    }

    with get_checkpointer() as checkpointer:
        graph = build_test_graph(checkpointer)

        result = graph.invoke(initial_state, config=config)

        print("\n========== GRAPH RESULT ==========")
        print(result)

        snapshot = graph.get_state(config)

        print("\n========== CHECKPOINT SNAPSHOT ==========")
        print("Values:", snapshot.values)
        print("Next:", snapshot.next)
        print("Tasks:", snapshot.tasks)


        approval_response = {
        "decision": "APPROVED",
        "approver_id": "ADMIN-001",
        "comments": "Follow-up message reviewed and approved."
        }

        print("\n========== RESUMING WORKFLOW ==========")

        result = graph.invoke(
            Command(resume=approval_response),
            config = config,
        )
        
        print("\n========== RESUMED RESULT ==========")
        print(result)

        snapshot = graph.get_state(config)

        print("\n========== FINAL CHECKPOINT ==========")
        print("snapshot:", snapshot)
        print("Thread ID:", snapshot.config["configurable"]["thread_id"])
        print("Values:", snapshot.values)
        print("Next:", snapshot.next)

if __name__ == "__main__":
    test_interrupt()