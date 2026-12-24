from langgraph.checkpoint.postgres import PostgresSaver

from loan_workflow.config.settings import settings


def get_checkpointer():
    return PostgresSaver.from_conn_string(settings.workflow_database_url)