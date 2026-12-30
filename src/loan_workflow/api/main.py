from fastapi import FastAPI
from loan_workflow.api.router import router

app = FastAPI(
    title = "Loan Application Agentic Workflow",
    description = "AI-powered Loan document verification and foolow-up workflow",
    version = "1.0.0",
    )

app.include_router(router)

@app.get("/health")
async def health_check():
    return {
        "status": "UP",
        "service": "loan-application-agentic-workflow",
    }

