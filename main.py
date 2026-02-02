from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from graph import graph_app
import os

app = FastAPI(
    title="TechGear Chatbot API",
    description="API for TechGear Electronics Customer Support Chatbot",
    version="1.0.0"
)

# mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    response: str
    classification: str

@app.get("/")
async def read_root():
    return FileResponse('static/index.html')

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Process a user query through the RAG chatbot workflow.
    """
    try:
        inputs = {"question": request.query}
        
        # Invoke the graph
        # invoke returns the final state
        result = graph_app.invoke(inputs)
        
        return ChatResponse(
            response=result.get("answer", "No response generated."),
            classification=result.get("classification", "UNKNOWN")
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok"}
