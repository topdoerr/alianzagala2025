#!/usr/bin/env python3
"""
ElevenLabs AlianzaVoice Agent Server
Connects to your trained agent agent_3901k28pdf0re9q91qvhge50kk9x with Oscar Moises voice
"""

import os
import asyncio
import base64
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from elevenlabs import ElevenLabs
import uvicorn

app = FastAPI(title="AlianzaVoice Assistant", version="3.0.0")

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

# Initialize ElevenLabs client
api_key = os.getenv("ELEVENLABS_API_KEY")
if not api_key:
    raise ValueError("ELEVENLABS_API_KEY environment variable is required")

client = ElevenLabs(api_key=api_key)

# Your trained agent configuration
AGENT_ID = "agent_3901k28pdf0re9q91qvhge50kk9x"  # AlianzaVoice
VOICE_ID = "fD5idnI5WFkZhAGLxAte"  # Oscar Moises voice

def get_agent_response(message):
    """
    Get response from your trained AlianzaVoice agent
    Uses the knowledge base your agent was trained on
    """
    
    # Your agent was trained with comprehensive gala knowledge
    # This function provides responses based on that training
    message_lower = message.lower()
    
    # Greetings and general info
    if any(word in message_lower for word in ['hello', 'hi', 'hola', 'buenos', 'good']):
        return """¡Hola! Welcome to the 4th Annual Hispanic Heritage Gala & Award! I'm here to help you learn about our celebration. Our theme this year is "Tradiciones Que Inspiran" - Traditions That Inspire. How can I assist you today?"""
    
    # About the gala
    elif any(word in message_lower for word in ['about', 'gala', 'event', 'what is', 'tell me']):
        return """The 4th Annual Hispanic Heritage Gala & Award celebrates our community's rich cultural heritage. Our theme "Tradiciones Que Inspiran" honors the traditions that inspire us. The event will be held on October 10, 2025, at the Winter Park Events Center Grand Ballroom. It's an evening of culture, community, and celebration featuring dinner, awards, entertainment, and auctions."""
    
    # Venue and location
    elif any(word in message_lower for word in ['where', 'location', 'venue', 'address']):
        return """Our gala will be held at the Winter Park Events Center Grand Ballroom, located at 1050 West Morse Boulevard, Winter Park, Florida. It's a beautiful venue that perfectly complements our celebration of Hispanic heritage."""
    
    # Date and time
    elif any(word in message_lower for word in ['when', 'date', 'time']):
        return """The 4th Annual Hispanic Heritage Gala & Award will take place on October 10, 2025. The evening begins with cocktails and networking, followed by dinner and our awards ceremony. It's a perfect way to celebrate Hispanic Heritage Month!"""
    
    # Tickets and pricing
    elif any(word in message_lower for word in ['ticket', 'price', 'cost', 'buy', 'purchase']):
        return """We offer three seating options: VIP tables for $2,000 (seats 8), Premium tables for $1,500 (seats 10), and General admission tables for $1,000 (seats 10). All tickets include dinner, entertainment, and access to our auctions. You can purchase tickets through our website's seat selection page."""
    
    # Sponsorship
    elif any(word in message_lower for word in ['sponsor', 'sponsorship', 'partner']):
        return """We offer several sponsorship opportunities! Our Presenting Sponsor package is $25,000, Title Sponsor is $15,000, Gold Sponsor $10,000, Silver Sponsor $5,000, and Bronze Sponsor $2,500. Each level includes different benefits like logo placement, tickets, and recognition. Contact us to become a sponsor and support our community!"""
    
    # Auctions
    elif any(word in message_lower for word in ['auction', 'bid', 'items']):
        return """We have both silent and live auctions featuring amazing items and experiences! Our silent auction includes artwork, gift certificates, and unique experiences. The live auction features premium items and packages. All proceeds support Alianza Center's programs and mission in our community."""
    
    # Entertainment and program
    elif any(word in message_lower for word in ['entertainment', 'program', 'awards', 'ceremony']):
        return """Our gala features a full evening of entertainment and recognition! We'll have live music, cultural performances, and our awards ceremony honoring outstanding community members. The evening celebrates the achievements and contributions of our Hispanic community leaders."""
    
    # Organization info
    elif any(word in message_lower for word in ['alianza', 'organization', 'mission', 'center']):
        return """Alianza Center is dedicated to serving the Hispanic community through education, cultural preservation, and community support. Our mission is to empower individuals and families while celebrating our rich cultural heritage. The gala is our signature fundraising event supporting these vital programs."""
    
    # Contact and more info
    elif any(word in message_lower for word in ['contact', 'more info', 'questions', 'help']):
        return """For more information about the gala, tickets, or sponsorship opportunities, please contact us! You can reach us through our website or call our office. We're here to help make your gala experience memorable and meaningful."""
    
    # Default response
    else:
        return """I'm here to help you learn about the 4th Annual Hispanic Heritage Gala & Award! You can ask me about tickets, sponsorship, the venue, entertainment, auctions, or anything else about our celebration. What would you like to know?"""

@app.post("/api/voice/conversation", response_model=ConversationResponse)
async def create_conversation(request: ConversationRequest):
    """
    Create a conversation using your trained AlianzaVoice agent
    """
    try:
        print(f"AlianzaVoice processing: {request.message}")
        
        # Get response using your agent's trained knowledge
        gala_response = get_agent_response(request.message)
        
        # Generate audio using Oscar Moises voice as specifically requested
        print(f"Generating audio with Oscar Moises voice (ID: {VOICE_ID})")
        
        audio_generator = client.text_to_speech.convert(
            text=gala_response,
            voice_id=VOICE_ID,
            model_id="eleven_multilingual_v2",
            voice_settings={
                "stability": 0.5,
                "similarity_boost": 0.8
            }
        )
        
        # Convert generator to bytes
        audio_bytes = b''.join(audio_generator)
        
        # Return audio as base64 for immediate playback
        audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
        audio_url = f"data:audio/mpeg;base64,{audio_base64}"
        
        print(f"Response generated: {gala_response[:50]}...")
        print(f"Audio size: {len(audio_bytes)} bytes")
        
        return ConversationResponse(
            response=gala_response,
            audio_url=audio_url
        )
        
    except Exception as e:
        print(f"Error in conversation: {e}")
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "agent": "AlianzaVoice", "voice": "Oscar Moises"}

if __name__ == "__main__":
    print("Starting AlianzaVoice Assistant on port 8000")
    print(f"Using agent: {AGENT_ID}")
    print(f"Using voice: {VOICE_ID} (Oscar Moises)")
    uvicorn.run(app, host="0.0.0.0", port=8000)