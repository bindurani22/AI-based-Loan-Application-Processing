from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.nodes.approval_nodes_9 import human_approval, record_approval_decision

def test_human_approval():

    builder = StateGraph(LoanApplicationState)

    builder.add_node("human_approval", human_approval)
    builder.add_node("record_approval_decision", record_approval_decision)

    builder.add_edge(START, "human_approval")
    builder.add_edge("human_approval", "record_approval_decision")
    builder.add_edge("record_approval_decision", END)

    checkpointer = MemorySaver()
    graph = builder.compile(checkpointer=checkpointer)

    config = {
        "configurable": {
            "thread_id": "test-approval-LA-1001"
        }
    }

    initial_state = {
        "application_id": "LA-1001",
        "followup_message": (
            "Please submit your latest salary slips."
        ),
        "missing_documents": ["SALARY_SLIPS"],
        "invalid_documents": [],
        "pending_documents": [],
    }

     # First invocation pauses at interrupt
    result = graph.invoke(initial_state, config=config)

    print("\n--- Workflow Paused ---")
    print(result)

    result = graph.invoke(
        Command(
            resume={
                "decision": "APPROVED",
                "approver_id": "USER-001",
                "comments": "Message reviewed and approved."
            }
        ),
        config=config,
    )

    print("\n--- Workflow Resumed ---")
    print(result)

    ##assert result["workflow_status"] == "APPROVED"


if __name__ == "__main__":
    test_human_approval()