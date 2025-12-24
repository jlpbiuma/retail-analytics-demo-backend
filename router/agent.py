from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
import httpx

router = APIRouter(prefix="/agent", tags=["agent"])

class ChatRequest(BaseModel):
    text: str
    user_id: Optional[int] = None
    is_authenticated: Optional[bool] = False

# Switched to production URL (removed -test)
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/retail-agent"

@router.post("/chat")
async def chat_with_agent(request: ChatRequest):
    try:
        print(f"DEBUG: Calling n8n at {N8N_WEBHOOK_URL} with user_id={request.user_id}")
        async with httpx.AsyncClient() as client:
            response = await client.post(
                N8N_WEBHOOK_URL,
                json={
                    "text": request.text,
                    "user_id": request.user_id,
                    "is_authenticated": request.is_authenticated
                },
                timeout=60.0
            )
            
            print(f"DEBUG: n8n response status: {response.status_code}")
            if response.status_code != 200:
                print(f"DEBUG: n8n error body: {response.text}")
                return {"output": f"Orchestrator Error: {response.text}"}
            
            data = response.json()
            output = None
            if isinstance(data, list) and len(data) > 0:
                output = data[0].get("output") or data[0].get("text")
            elif isinstance(data, dict):
                output = data.get("output") or data.get("text")
            
            return {"output": output or "I received your message but could not generate a response."}

    except httpx.ConnectError:
        return {"output": "Could not connect to n8n service. Please ensure it is running on port 5678."}
    except Exception as e:
        print(f"DEBUG: Exception in agent proxy: {str(e)}")
        return {"output": f"Internal Error: {str(e)}"}
