from fastapi import FastAPI

app = FastAPI(
    title = "Loan Application Agentic Workflow",
    description = "AI-powered Loan document verification and foolow-up workflow",
    version = "1.0.0",
    )

@app.get("/health")
async def health_check():
    return {
        "status": "UP",
        "service": "loan-application-agentic-workflow",
    }

