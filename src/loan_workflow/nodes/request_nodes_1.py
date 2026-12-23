from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from loan_workflow.models.state import LoanApplicationState
from loan_workflow.services.ollama_services import get_llm

class RequestUnderstanding(BaseModel):
    intent: Literal["DOCUMENT_CHECK", "OTHER"] = Field( 
        description = "The intent of the user's request"
    )

def understand_request(state: LoanApplicationState) -> dict:

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        RequestUnderstanding
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system", 
            """
            You are an assistant for a bank loan application
            document verification workflow.

            Interpret the user's request.

            Return DOCUMENT_CHECK if the user wants to:
            - Check submitted loan documents.
            - Verify document completeness.
            - Identify missing or invalid documents.

            Return OTHER for unrelated requests.

            Do not make loan eligibility or credit decisions.

            """
        ),
        (
            "human",
            "User request: {request}"

        ),
    ])

    print(prompt.input_variables)

    chain = prompt | structured_llm

    result = chain.invoke({
        "request": state.get("request", "")})
    
    #print("result.intent", result.intent)
    return {
      

        "request_intent": result.intent
    }


 

