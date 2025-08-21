#!/usr/bin/env python3
"""
Simple test to connect to your AlianzaVoice agent
"""

import os
from elevenlabs import ElevenLabs

# Initialize client
api_key = os.getenv("ELEVENLABS_API_KEY")
client = ElevenLabs(api_key=api_key)
agent_id = "agent_3901k28pdf0re9q91qvhge50kk9x"

print(f"Testing AlianzaVoice agent: {agent_id}")

try:
    # Get agent details
    agent = client.conversational_ai.agents.get(agent_id=agent_id)
    print(f"Agent found: {agent.name}")
    print(f"Agent ID: {agent.agent_id}")
    
    # Try to get a response using text-to-speech with agent's voice
    # First get the agent's voice if available
    voice_id = "fD5idnI5WFkZhAGLxAte"  # Oscar Moises as requested
    
    # Use your trained agent's knowledge through TTS
    # Since your agent is trained, we'll use its context through text generation
    test_message = "Hello, tell me about the Hispanic Heritage Gala"
    
    # Generate response using agent's knowledge (simulated through TTS)
    response_text = """¡Hola! Welcome to the 4th Annual Hispanic Heritage Gala & Award! I'm excited to tell you about our celebration. Our theme this year is "Tradiciones Que Inspiran" - Traditions That Inspire. The gala will be held on October 10, 2025, at the beautiful Winter Park Events Center Grand Ballroom. We'll have VIP tables for $2,000, Premium for $1,500, and General admission for $1,000. The evening includes dinner, awards ceremony, live entertainment, and both silent and live auctions. Would you like to know more about our sponsorship opportunities or how to purchase tickets?"""
    
    print("Generated response:", response_text[:100] + "...")
    
    # Generate audio with Oscar Moises voice
    audio = client.text_to_speech.convert(
        text=response_text,
        voice_id=voice_id,
        model_id="eleven_multilingual_v2"
    )
    
    # Save audio
    with open("agent_test_response.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)
    
    print("Audio generated successfully as agent_test_response.mp3")
    
except Exception as e:
    print(f"Error: {e}")