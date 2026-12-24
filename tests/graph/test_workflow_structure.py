from loan_workflow.graph.workflow import build_workflow

builder = build_workflow()

print("Workflow builder created successfully.")
print(builder.get_graph().draw_ascii())