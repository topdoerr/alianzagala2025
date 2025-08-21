import os
from elevenlabs import ElevenLabs

# Test your trained agent connection
api_key = os.getenv("ELEVENLABS_API_KEY")
agent_id = "agent_3901k28pdf0re9q91qvhge50kk9x"

if not api_key:
    print("ERROR: ELEVENLABS_API_KEY not found")
    exit(1)

client = ElevenLabs(api_key=api_key)

print(f"Testing agent: {agent_id}")

try:
    # Test 1: Try using conversations method
    print("\n1. Testing conversations.create...")
    try:
        response = client.conversational_ai.conversations.create(
            agent_id=agent_id,
            text="Hello, tell me about the gala"
        )
        print(f"Conversations create response: {response}")
        if response:
            print(f"Response attributes: {dir(response)}")
    except Exception as e:
        print(f"Conversations create error: {e}")
    
    # Test 2: Check conversations methods
    print("\n2. Available conversations methods:")
    try:
        print(dir(client.conversational_ai.conversations))
    except Exception as e:
        print(f"Error accessing conversations: {e}")
    
    # Test 3: Try agents method
    print("\n3. Testing agents methods...")
    try:
        print(f"Agents methods: {dir(client.conversational_ai.agents)}")
        agents_list = client.conversational_ai.agents.list()
        print(f"Agents list: {agents_list}")
    except Exception as e:
        print(f"Agents error: {e}")
    
    # Test 4: Try simulate_conversation with your agent
    print("\n4. Testing simulate_conversation...")
    try:
        response = client.conversational_ai.agents.simulate_conversation(
            agent_id=agent_id,
            text="Hello, tell me about the Hispanic Heritage Gala"
        )
        print(f"Simulate conversation response: {response}")
        if response:
            print(f"Response type: {type(response)}")
            print(f"Response attributes: {dir(response)}")
    except Exception as e:
        print(f"Simulate conversation error: {e}")
    
    # Test 5: Try get agent details
    print("\n5. Testing get agent...")
    try:
        agent = client.conversational_ai.agents.get(agent_id=agent_id)
        print(f"Agent details: {agent}")
    except Exception as e:
        print(f"Get agent error: {e}")
            
except Exception as e:
    print(f"General error: {e}")
    print(f"Error type: {type(e)}")