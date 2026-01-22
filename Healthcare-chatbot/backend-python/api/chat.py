from fastapi import APIRouter
from pydantic import BaseModel
from services.llm_service import llm_service
from services.rag_service import rag_service

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat_endpoint(request: ChatRequest):
    user_message = request.message
    
    # 1. Retrieve context (RAG)
    context = rag_service.retrieve_context(user_message)
    
    # 2. Generate response (LLM)
    response = llm_service.generate_response(user_message, context)
    
    return {"response": response}
