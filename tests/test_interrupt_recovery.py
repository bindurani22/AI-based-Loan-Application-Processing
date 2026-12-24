from typing import TypedDict

import sys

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
    return {"workflow_status": "WAITING_FOR_APPROVAL"}


def complete_workflow(state: ApprovalTestState) -> dict:
    print("Completing workflow...")
    return {"workflow_status": "COMPLETED"}


def build_test_graph(checkpointer):
    builder = StateGraph(ApprovalTestState)

    builder.add_node("prepare_approval", prepare_approval)
    builder.add_node("human_approval", human_approval)
    builder.add_node("complete_workflow", complete_workflow)

    builder.add_edge(START, "prepare_approval")
    builder.add_edge("prepare_approval", "human_approval")
    builder.add_edge("human_approval", "complete_workflow")
    builder.add_edge("complete_workflow", END)

    return builder.compile(checkpointer=checkpointer)

THREAD_ID = "loan-app-LA-1001-approval-test"

config = {
    "configurable": {
        "thread_id": THREAD_ID
    }
}

def start_workflow():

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

        print("Starting workflow...")

        result = graph.invoke(initial_state, config=config)

        print("\nWorkflow paused:")
        print(result)

        snapshot = graph.get_state(config)

        print("\nThread ID:", snapshot.config["configurable"]["thread_id"])
        print("Next:", snapshot.next)

def resume_workflow():

    approval_response = {
        "decision": "APPROVED",
        "approver_id": "ADMIN-001",
        "comments": "Approved after application restart."
    }

    with get_checkpointer() as checkpointer:

        graph = build_test_graph(checkpointer)

        print("Reconnecting to existing workflow...")
        print("Thread ID:", THREAD_ID)

        snapshot = graph.get_state(config)

        print("Previous workflow state:", snapshot.values)
        print("Pending nodes:", snapshot.next)

        print("\nResuming workflow...")

        result = graph.invoke(
            Command(resume=approval_response),
            config=config,
        )

        print("\nFinal workflow result:")
        print(result)

        print("\nFinal checkpoint:")
        print(graph.get_state(config).values)
        print("Next:", graph.get_state(config).next)


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python tests/test_interrupt_recovery.py [start|resume]")
        sys.exit(1)

    action = sys.argv[1].lower()

    if action == "start":
        start_workflow()

    elif action == "resume":
        resume_workflow()

    else:
        print("Invalid action. Use start or resume.")