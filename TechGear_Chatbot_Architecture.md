# TechGear Electronics Chatbot - Architecture Design Plan

This document outlines the architecture and implementation plan for a RAG-based Customer Support Chatbot using ChromaDB, LangChain, LangGraph, and FastAPI.

## Goal Description
Build a customer support chatbot that answers technical product questions using a retrieval-augmented generation (RAG) approach. The system will intelligently classify user queries to either answer them using a knowledge base or escalate them if they are off-topic or complex.

## High-Level Architecture

The system is composed of four main modules:
1.  **Ingestion Pipeline**: Processes the knowledge base and populates the vector store.
2.  **RAG Core**: Handles retrieval and answer generation using Google Gemini.
3.  **Workflow Engine (LangGraph)**: Orchestrates the conversation flow (Classify -> Respond/Escalate).
4.  **API Layer (FastAPI)**: Exposes the chatbot via REST endpoints and provides Swagger documentation.

```mermaid
graph TD
    User[User] -->|POST /chat| API[FastAPI Endpoint]
    API -->|Query| Graph[LangGraph Agent]
    
    subgraph "LangGraph Workflow"
        Start((Start)) --> Classifier[Classifier Node]
        Classifier -->|Product Question| RAG[RAG Responder Node]
        Classifier -->|General/Returns/Other| Escalation[Escalation Node]
        
        subgraph "RAG System"
            RAG -->|Retrieve| Chroma[(ChromaDB)]
            Chroma -->|Context| Gemini[Gemini LLM]
            Gemini -->|Answer| RAG
        end
        
        Escalation -->|Standard Msg| End((End))
        RAG -->|Generated Answer| End
    end
    
    Graph -->|JSON Response| API
    API -->|Response| User
```

## Detailed Component Design

### 1. Data Ingestion (`ingest.py`)
Responsible for preparing the knowledge base.
*   **Input**: `knowledge_base.txt` (Text file provided later).
*   **Process**:
    1.  **Load**: Use `TextLoader` to read the file.
    2.  **Split**: Use `RecursiveCharacterTextSplitter` (e.g., chunk size 1000, overlap 200) to create manageable chunks.
    3.  **Embed**: Use `GoogleGenerativeAIEmbeddings` to convert chunks to vectors.
    4.  **Store**: Persist vectors in `Chroma` (local persistence).

### 2. RAG Chain Implementation (`rag.py`)
Encapsulates the logic for retrieval and answer generation.
*   **Retriever**: Configured from the Chroma vector store (e.g., top-k=3).
*   **LLM**: Google Gemini (via `ChatGoogleGenerativeAI`).
*   **Prompt**: System prompt enforcing the persona of "TechGear Support".
*   **Chain**: `create_retrieval_chain` or `LCEL` equivalent using `retriever | prompt | llm`.

### 3. LangGraph Workflow (`workflow.py`)
Manages the decision logic.
*   **State Schema**:
    ```python
    class AgentState(TypedDict):
        question: str
        context: str
        classification: str
        answer: str
    ```
*   **Nodes**:
    *   `classifier_node`: Uses LLM to classify input into `PRODUCT`, `RETURNS`, or `ESCALATE`.
    *   `rag_node`: Invokes the RAG chain to get an answer.
    *   `escalation_node`: Returns a predefined message (e.g., "Please contact human support at...").
*   **Edges**:
    *   Conditional edge from `classifier_node` based on the classification result.

### 4. FastAPI Application (`main.py`)
Provides the interface for the chatbot.
*   **Endpoint**: `POST /chat`
*   **Request Model**:
    ```json
    {
      "query": "How do I reset my X1000 headphones?"
    }
    ```
*   **Response Model**:
    ```json
    {
      "response": "To reset the X1000...",
      "classification": "PRODUCT"
    }
    ```
*   **Documentation**: FastAPI automatically provides Swagger UI at `/docs` and ReDoc at `/redoc`.

## Proposed File Structure
```
/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app & endpoints
│   ├── graph.py         # LangGraph definition
│   ├── nodes.py         # Node functions (classifier, rag, escalation)
│   ├── rag.py           # RAG chain setup
│   └── models.py        # Pydantic models
├── data/
│   └── knowledge_base.txt
├── ingest.py            # Script to populate vector DB
├── requirements.txt     # Python dependencies
└── .env                 # API Keys
```
