loan_applications = {
    "LA-1001":{
        "application_id": "LA-1001",
        "customer_id": "CUST-1001",
        "loan_id": "UUID-1001",
        "application_status": "DOCUMENT_VERIFICATION",
    }
}


def get_application(application_id: str):
    return loan_applications.get(application_id)


def update_application_status(
        application_id: str, 
        application_status: str
        ):

    application = loan_applications.get(application_id)
    if application is None:
        return None

    application["application_status"] = application_status
    return application

 