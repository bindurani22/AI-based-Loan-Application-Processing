from fastapi import FastAPI

from mock_services.loan_service.router import router as loan_router
from mock_services.document_service.router import router as document_router
from mock_services.notification_service.router import router as notification_router


app = FastAPI(
    title="Mock Banking Services",
    description="Mock APIs for loan application processing",
    version="0.1.0",
)

app.include_router(loan_router)
app.include_router(document_router)
app.include_router(notification_router)



@app.get("/health")
async def health_check():
    return {"status": "UP"}
