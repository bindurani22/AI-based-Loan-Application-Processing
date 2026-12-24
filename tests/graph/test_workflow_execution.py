from pprint import pprint

from loan_workflow.graph.workflow import build_workflow

def test_workflow_execution():
    graph = build_workflow()

    initial_state = {
        "request": "Please check the documents for loan application LA-1002"
    }

    result = graph.invoke(initial_state)

    print("\n========== WORKFLOW FINAL STATE ==========")
    pprint(result)

    print("\n========== EXECUTION SUMMARY ==========")

    print("Application ID:", result.get("application_id"))
    print("Workflow Status:", result.get("workflow_status"))
    print("Application Details:", result.get("application_details"))
    print("Cycle ID:", result.get("cycle_id"))
    print("Cycle Version:", result.get("cycle_version"))
    print("Required Documents:", result.get("required_documents"))
    print("Submitted Documents:", result.get("submitted_documents"))
    print("Missing Documents:", result.get("missing_documents"))
    print("Invalid Documents:", result.get("invalid_documents"))
    print("Pending Documents:", result.get("pending_documents"))
    print("Error:", result.get("error"))


if __name__ == "__main__":
    test_workflow_execution()