from langchain_ollama import ChatOllama

from loan_workflow.config.settings import settings


def get_llm():
    return ChatOllama(
        model=settings.ollama_model,      
        temperature=settings.ollama_temperature,
        base_url=settings.ollama_base_url,
    )

    
if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Explain your role in one sentence")
    print(response.content)

