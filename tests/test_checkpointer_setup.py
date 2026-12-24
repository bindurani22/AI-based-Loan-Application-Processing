from loan_workflow.database.checkpointer import get_checkpointer

with get_checkpointer() as checkpointer:
    checkpointer.setup()

    print("PostgreSQL checkpointer initialized successfully.")