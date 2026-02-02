from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from rag import rag_chain

# Initialize LLM for classification (same model)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

class ClassificationSchema(BaseModel):
    category: str = Field(description="The category of the user query: 'PRODUCT', 'RETURNS', or 'ESCALATE'")

def classify_node(state):
    """
    Classifies the user's question into one of three categories.
    """
    question = state["question"]
    
    system_prompt = """You are a helpful customer support assistant.
    Classify the following user query into one of these categories:
    1. PRODUCT: Questions about product features, specs, price, or warranty.
    2. RETURNS: Questions about returning a product or refund policy.
    3. ESCALATE: Questions that are off-topic, abusive, or require human intervention (e.g. order status, tracking, complaints).
    
    Output ONLY the category name."""
    
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=question)
    ])
    
    category = response.content.strip().upper()
    # Normalize result
    if "PRODUCT" in category:
        category = "PRODUCT"
    elif "RETURNS" in category:
        category = "RETURNS"
    else:
        category = "ESCALATE"
        
    return {"classification": category}

def rag_node(state):
    """
    Generates an answer using the RAG chain.
    """
    question = state["question"]
    try:
        response = rag_chain.invoke(question)
        return {"answer": response}
    except Exception as e:
        return {"answer": "I'm sorry, I encountered an error searching for that information."}

def escalation_node(state):
    """
    Provides a standard escalation message.
    """
    classification = state.get("classification", "ESCALATE")
    
    if classification == "RETURNS":
        msg = "For return requests, please visit our Returns Portal at returns.techgear.com or email support@techgear.com. Our policy is 7-day no-questions-asked."
    else:
        msg = "I cannot answer this question properly. Please contact our human support team at support@techgear.com available Mon-Sat, 9AM-6PM IST."
        
    return {"answer": msg}
