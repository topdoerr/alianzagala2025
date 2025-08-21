#!/usr/bin/env python3
"""
Python FastAPI server for ElevenLabs voice integration
Handles conversational AI with the user's trained agent
"""

import os
import asyncio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from elevenlabs import ElevenLabs
import uvicorn

# Initialize ElevenLabs client
client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))

app = FastAPI(title="Gala Voice Assistant", version="1.0.0")

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConversationRequest(BaseModel):
    message: str

class ConversationResponse(BaseModel):
    response: str
    audio_url: str = None
    conversation_id: str = None

@app.post("/api/voice/conversation", response_model=ConversationResponse)
async def create_conversation(request: ConversationRequest):
    """
    Create a conversation with the ElevenLabs agent
    """
    try:
        # Use your specific agent ID
        agent_id = "agent_3901k28pdf0re9q91qvhge50kk9x"
        
        # Create conversation with the agent using correct API
        conversation = client.conversational_ai.conversations.create(agent_id=agent_id)
        
        # Send the user's message  
        response = client.conversational_ai.conversations.add_user_message(
            conversation_id=conversation.conversation_id,
            message=request.message
        )
        
        return ConversationResponse(
            response=response.message if hasattr(response, 'message') else "I'm here to help with the Hispanic Heritage Gala!",
            audio_url=response.audio_url if hasattr(response, 'audio_url') else None,
            conversation_id=conversation.conversation_id
        )
        
    except Exception as e:
        print(f"Error in conversation: {e}")
        # Fallback response for gala-specific questions
        fallback_response = get_fallback_response(request.message)
        return ConversationResponse(
            response=fallback_response,
            audio_url=None,
            conversation_id=None
        )

def get_fallback_response(message: str) -> str:
    """
    Provide fallback responses for common gala questions
    """
    message_lower = message.lower()
    
    if any(word in message_lower for word in ['when', 'date', 'time']):
        return "The 4th Annual Hispanic Heritage Gala is on Thursday, October 10th, 2025, from 6:00 PM to 11:00 PM at the Winter Park Events Center Grand Ballroom."
    
    elif any(word in message_lower for word in ['ticket', 'price', 'cost', 'buy']):
        return "Tickets are available in three categories: VIP tables at $150 per person (8 seats), Premium tables at $75 per person (10 seats), and General admission at $50 per person (10 seats)."
    
    elif any(word in message_lower for word in ['where', 'location', 'venue']):
        return "The gala will be held at the Winter Park Events Center Grand Ballroom, located at 1050 West Morse Boulevard in Winter Park, Florida."
    
    elif any(word in message_lower for word in ['sponsor', 'partnership']):
        return "We offer several sponsorship levels from $2,500 to $25,000, each with various benefits like reserved seating, recognition, and networking opportunities."
    
    else:
        return "I'm here to help you with information about the Hispanic Heritage Gala on October 10th, 2025. You can ask me about tickets, location, time, sponsorship opportunities, or anything else about our celebration!"

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "gala-voice-assistant"}

if __name__ == "__main__":
    port = int(os.getenv("PYTHON_PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0", port=port)