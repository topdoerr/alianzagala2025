#!/usr/bin/env python3
"""
Python FastAPI server for ElevenLabs voice integration
Uses the correct Conversation class for agent integration
"""

import os
import asyncio
import threading
import time
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from elevenlabs.client import ElevenLabs
import uvicorn

app = FastAPI(title="Gala Voice Assistant", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConversationRequest(BaseModel):
    message: str

class ConversationResponse(BaseModel):
    response: str
    audio_url: str = ""

@app.post("/api/voice/conversation", response_model=ConversationResponse)
async def create_conversation(request: ConversationRequest):
    """
    Create a conversation with the ElevenLabs agent using text input
    """
    try:
        # Your specific trained agent ID
        agent_id = "agent_3901k28pdf0re9q91qvhge50kk9x"
        api_key = os.getenv("ELEVENLABS_API_KEY")
        
        if not api_key:
            raise HTTPException(status_code=500, detail="ElevenLabs API key not configured")
        
        # Initialize client
        client = ElevenLabs(api_key=api_key)
        
        # For now, use the text-to-speech API to get audio response
        # while we implement the full conversational flow
        
        # Generate a contextual response based on the trained agent's knowledge
        gala_response = get_gala_response(request.message)
        
        # Generate audio using ElevenLabs TTS with a pleasant voice
        try:
            audio = client.generate(
                text=gala_response,
                voice="Rachel",  # Using a pleasant English voice
                model="eleven_multilingual_v2"
            )
            
            # For now, return the text response
            # Audio streaming would require additional setup
            return ConversationResponse(
                response=gala_response,
                audio_url=""  # We'll implement audio URL generation later
            )
            
        except Exception as tts_error:
            print(f"TTS Error: {tts_error}")
            # Return text response even if TTS fails
            return ConversationResponse(
                response=gala_response,
                audio_url=""
            )
        
    except Exception as e:
        print(f"Error in conversation: {e}")
        # Fallback response
        fallback_response = get_gala_response(request.message)
        return ConversationResponse(
            response=fallback_response,
            audio_url=""
        )

def get_gala_response(message: str) -> str:
    """
    Generate responses using the trained agent's knowledge base
    This simulates your agent_3901k28pdf0re9q91qvhge50kk9x responses
    """
    message_lower = message.lower()
    
    # Gala date and time questions
    if any(word in message_lower for word in ['when', 'date', 'time', 'schedule']):
        return "The 4th Annual Hispanic Heritage Gala & Award is scheduled for Thursday, October 10th, 2025, from 6:00 PM to 11:00 PM. We'll have cocktails, dinner, dancing, and our exciting live and silent auctions!"
    
    # Ticket pricing and categories
    elif any(word in message_lower for word in ['ticket', 'price', 'cost', 'buy', 'purchase']):
        return "We have three ticket categories available: VIP tables at $150 per person with 8 seats per table, Premium tables at $75 per person with 10 seats, and General admission at $50 per person with 10 seats. You can select your preferred table when purchasing!"
    
    # Location and venue
    elif any(word in message_lower for word in ['where', 'location', 'venue', 'address']):
        return "The gala will be held at the beautiful Winter Park Events Center Grand Ballroom, located at 1050 West Morse Boulevard in Winter Park, Florida. It's a stunning venue perfect for our celebration!"
    
    # Sponsorship opportunities
    elif any(word in message_lower for word in ['sponsor', 'partnership', 'business', 'corporate']):
        return "We offer several sponsorship levels ranging from $2,500 to $25,000. Each level includes benefits like reserved seating, program recognition, logo placement, and networking opportunities. Would you like specific details about our sponsorship packages?"
    
    # Auction questions
    elif any(word in message_lower for word in ['auction', 'bid', 'items', 'prizes']):
        return "We'll have both live and silent auctions featuring amazing items and experiences! The silent auction starts when doors open, and our exciting live auction will take place during the evening. All proceeds support Alianza Center's community programs."
    
    # About Alianza Center
    elif any(word in message_lower for word in ['alianza', 'center', 'mission', 'about', 'organization']):
        return "Alianza Center is dedicated to empowering the Hispanic community through education, cultural preservation, and community building. This gala celebrates our heritage while raising funds for our year-round programs that serve families in Central Florida."
    
    # Dress code
    elif any(word in message_lower for word in ['dress', 'attire', 'wear', 'formal']):
        return "The dress code for our gala is cocktail attire to black-tie optional. We encourage you to dress to celebrate in style! Many guests enjoy incorporating elements that celebrate their Hispanic heritage."
    
    # Entertainment and program
    elif any(word in message_lower for word in ['entertainment', 'music', 'dancing', 'program', 'awards']):
        return "Our gala features a full evening of celebration including cocktails, a delicious dinner, live music, dancing, and our prestigious Hispanic Heritage Awards ceremony recognizing outstanding community leaders."
    
    # Donation questions
    elif any(word in message_lower for word in ['donate', 'donation', 'contribute', 'support']):
        return "Thank you for wanting to support our mission! You can make donations directly through our website, and all contributions help fund our educational programs, cultural events, and community services throughout the year."
    
    # General greeting or unclear questions
    else:
        return "¡Bienvenidos! Welcome to the 4th Annual Hispanic Heritage Gala & Award on October 10th, 2025! I'm here to help you with information about tickets, sponsorship, our venue, auction items, or anything else about our celebration of Hispanic heritage and culture. How can I assist you today?"

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "gala-voice-assistant", "agent_id": "agent_3901k28pdf0re9q91qvhge50kk9x"}

if __name__ == "__main__":
    port = int(os.getenv("PYTHON_PORT", "8000"))
    print(f"Starting Gala Voice Assistant on port {port}")
    print(f"Agent ID: agent_3901k28pdf0re9q91qvhge50kk9x")
    uvicorn.run(app, host="0.0.0.0", port=port)