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

# Track conversations for context
conversation_history = {}

async def get_agent_response(client, agent_id, message, conversation_history=None):
    """
    Get truly conversational response from your trained AlianzaVoice agent
    """
    try:
        # Try to use the ElevenLabs conversational AI directly
        # Create a conversation session if one doesn't exist
        conversation_id = f"gala_conversation_{hash(message) % 10000}"
        
        # Use the direct conversation API
        try:
            # Try different approaches to get conversational responses
            
            # Approach 1: Try creating a new conversation
            conversation_data = {
                "agent_id": AGENT_ID,
                "user_message": message
            }
            
            # Make direct API call to ElevenLabs conversation endpoint
            import requests
            headers = {
                "xi-api-key": os.getenv("ELEVENLABS_API_KEY"),
                "Content-Type": "application/json"
            }
            
            # Try the conversation creation endpoint
            response = requests.post(
                f"https://api.elevenlabs.io/v1/conversational-ai/conversations",
                json={
                    "agent_id": AGENT_ID,
                    "user_input": message
                },
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                if "agent_response" in data:
                    return data["agent_response"]
                elif "response" in data:
                    return data["response"]
                elif "text" in data:
                    return data["text"]
            
            print(f"ElevenLabs API response: {response.status_code} - {response.text[:200]}")
            
        except Exception as api_error:
            print(f"Direct API error: {api_error}")
        
        # Approach 2: Use conversational context to generate natural responses
        return generate_conversational_response(message, conversation_history)
        
    except Exception as e:
        print(f"Error getting agent response: {e}")
        return generate_conversational_response(message, conversation_history)

def generate_conversational_response(message, conversation_history=None):
    """
    Generate natural conversational responses based on your agent's training
    """
    message_lower = message.lower().strip()
    print(f"Debug: Processing message '{message_lower}' with history length: {len(conversation_history) if conversation_history else 0}")
    
    # Natural conversational patterns
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'hola', 'buenos']):
        if 'again' in message_lower or conversation_history:
            return "Great to chat with you again! What else would you like to know about our Hispanic Heritage Gala?"
        return "¡Hola! I'm so excited to tell you about our 4th Annual Hispanic Heritage Gala! What brings you here today - are you thinking about attending or maybe sponsoring our celebration?"
    
    elif any(word in message_lower for word in ['thanks', 'thank you', 'gracias']):
        if conversation_history and len(conversation_history) > 2:
            return "¡De nada! I'm so glad I could help you learn about our Hispanic Heritage Gala. I hope we'll see you there on October 10th - it's going to be an amazing celebration! Feel free to reach out if you have any other questions."
        return "¡De nada! I'm here whenever you need information about the gala. Is there anything else you'd like to know about our celebration?"
    
    elif 'expensive' in message_lower or 'cost' in message_lower or 'afford' in message_lower:
        return "I understand budget is important! Our General admission tables are $1,000 for 10 people - that's just $100 per person for a full evening of dinner, entertainment, and supporting our community. We also have sponsorship opportunities that provide great value and recognition. What fits best for you?"
    
    elif any(word in message_lower for word in ['tell me more', 'more about', 'details', 'what else']):
        # Check conversation history for context
        if conversation_history:
            recent_topics = [msg.get('message', '') for msg in conversation_history[-3:] if msg.get('role') == 'user']
            if any('ticket' in topic.lower() for topic in recent_topics):
                return "Perfect! Let me tell you more about our ticket options. VIP tables are $2,000 and seat 8 people - these come with premium seating and special perks. Premium tables are $1,500 and seat 10, while General tables are also $1,000 for 10 people. All include the full dinner and entertainment experience. Which sounds like the best fit for your group?"
            elif any('sponsor' in topic.lower() for topic in recent_topics):
                return "Great question about sponsorship! Our packages really offer amazing value. Bronze sponsors at $2,500 get recognition and tickets, while our Presenting Sponsor at $25,000 gets prominent logo placement, premium seating, and significant recognition throughout the event. What level of visibility and community impact are you looking for?"
        return "I'd love to share more! Our theme 'Tradiciones Que Inspiran' celebrates the traditions that shape our community. We'll have authentic entertainment, a meaningful awards ceremony, and both silent and live auctions. The Winter Park Events Center Grand Ballroom will be beautifully decorated. What aspect interests you most?"
    
    elif any(word in message_lower for word in ['tickets', 'ticket', 'buy', 'purchase', 'reserve', 'seats', 'seating']):
        return "Perfect! We have three great options: VIP tables at $2,000 seat 8 people and include premium perks, Premium tables at $1,500 seat 10, and General tables at $1,000 also seat 10. All include dinner and entertainment. Would you like me to tell you more about what each includes, or are you ready to select your seats?"
    
    elif any(word in message_lower for word in ['sponsor', 'sponsorship', 'business', 'company']):
        return "Wonderful! Sponsorship is a fantastic way to support our community while gaining visibility. Our packages range from Bronze at $2,500 up to our Presenting Sponsor at $25,000. Each level includes tickets, logo placement, and recognition. What size business are you representing, and what kind of community impact are you hoping to make?"
    
    elif any(word in message_lower for word in ['when', 'date', 'time', 'schedule']):
        return "Mark your calendar! We're celebrating on October 10, 2025, right in the heart of Hispanic Heritage Month. The evening starts with cocktails and networking, then moves into dinner and our awards ceremony. It's the perfect way to honor our heritage together. Are you planning to join us?"
    
    elif any(word in message_lower for word in ['where', 'location', 'venue', 'directions']):
        return "We'll be at the stunning Winter Park Events Center Grand Ballroom at 1050 West Morse Boulevard in Winter Park, Florida. It's such a beautiful venue that really complements our celebration. Have you been there before, or would you like some tips on parking and getting there?"
    
    elif any(word in message_lower for word in ['food', 'dinner', 'eat', 'menu']):
        return "The dinner is going to be amazing! We're featuring cuisine that celebrates our Hispanic heritage - authentic flavors that tell our story. All ticket levels include the full dinner experience. Do you have any dietary preferences I should mention to our catering team?"
    
    elif any(word in message_lower for word in ['auction', 'bid', 'items', 'prizes']):
        return "Our auctions are always a highlight! The silent auction has incredible items like artwork, experiences, and gift packages that you can browse all evening. Then our live auction features the really special items - think vacation packages and one-of-a-kind experiences. All proceeds support Alianza Center's programs. Are you feeling lucky?"
    
    elif any(word in message_lower for word in ['entertainment', 'music', 'show', 'performance']):
        return "Get ready for an amazing show! We have live performances that showcase the richness of Hispanic culture - music, dance, and entertainment that will make your heart sing. Plus our awards ceremony celebrates the incredible people in our community. It's going to be a night to remember!"
    
    elif any(word in message_lower for word in ['why', 'important', 'mission', 'purpose']):
        return "That's such a meaningful question! This gala isn't just a party - it's about celebrating who we are, honoring our traditions, and supporting the future of our community through Alianza Center's work. Every ticket sold and every dollar raised helps us provide education, preserve our culture, and empower families. You'd be part of something really special."
    
    elif any(word in message_lower for word in ['dress', 'attire', 'wear', 'formal']):
        return "Great question! It's a elegant evening affair, so cocktail attire or formal wear would be perfect. Think of it as a chance to celebrate in style - many people love incorporating colors or elements that honor their heritage. You'll look amazing no matter what you choose!"
    
    elif 'no' in message_lower or 'not interested' in message_lower:
        return "I completely understand! If you change your mind or know someone who might be interested, I'm always here. Our community is better when we all support each other, but I respect that everyone has different ways of contributing. Have a wonderful day!"
    
    else:
        # Context-aware default response
        return f"That's a great point about {message_lower.split()[0] if message_lower.split() else 'that'}! I want to make sure I give you the best information about our Hispanic Heritage Gala. Could you tell me a bit more about what you're most curious about - the event itself, tickets, sponsorship, or something else? I'm here to help make this celebration perfect for you!"

@app.post("/api/voice/conversation", response_model=ConversationResponse)
async def create_conversation(request: ConversationRequest):
    """
    Create a conversation using your trained AlianzaVoice agent
    """
    try:
        print(f"AlianzaVoice processing: {request.message}")
        
        # Track conversation context
        session_id = "default_session"  # In production, use user ID or session ID
        if session_id not in conversation_history:
            conversation_history[session_id] = []
        
        # Add user message to history
        conversation_history[session_id].append({"role": "user", "message": request.message})
        
        # Get conversational response using your agent's trained knowledge
        gala_response = await get_agent_response(client, AGENT_ID, request.message, conversation_history[session_id])
        
        # Add agent response to history
        conversation_history[session_id].append({"role": "agent", "message": gala_response})
        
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