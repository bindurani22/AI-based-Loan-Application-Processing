from langchain_core.prompts import ChatPromptTemplate

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.services.ollama_services import get_llm

def draft_folllowup(state: LoanApplicationState) -> dict:

    prompt = ChatPromptTemplate.from_messages([
        (
            "system", 
            """
            You are a professional customer communication assistant
            working for a bank.

            Draft a polite and concise follow-up message to a loan
            applicant
            Rules:
            - Mention missing documents and request submission.
            - Mention invalid documents and request corrected versions.
            - Mention pending documents as still under verification.
            - Do not invent document requirements.
            - Do not make loan eligibility or approval decisions.
            - Do not include internal workflow details.
            - Use professional and customer-friendly language.
            """
        ),
        (
            "human",
            """
            Application ID: {application_id}
            Missing documents: {missing_documents}
            Invalid documents: {invalid_documents}
            Pending documents: {pending_documents}

            Draft the customer follow-up message.
            """
        ),  
    ])

    chain = prompt | get_llm()

    response = chain.invoke({
        "application_id": state["application_id"],
        "missing_documents": state["missing_documents"],
        "invalid_documents": state["invalid_documents"],
        "pending_documents": state["pending_documents"],
    })

    return{
        "followup_message": response.content.strip()
    }

