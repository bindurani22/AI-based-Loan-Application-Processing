from fastapi import FastAPI

from mock_services.loan_service.router import router as loan_router

app = FastAPI(
    title="Mock Banking Services",
    description="Mock APIs for loan application processing",
    version="0.1.0",
)

app.include_router(loan_router)


@app.get("/health")
async def health_check():
    return {"status": "UP"}
