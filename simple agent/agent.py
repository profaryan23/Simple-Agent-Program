import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Force find the absolute path of the directory containing agent.py
current_dir = Path(__file__).resolve().parent
env_path = current_dir / '.env'

# 2. Load the environment file explicitly
load_dotenv(dotenv_path=env_path)

# 3. Grab the API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print(" Error: API key not found. Please check your .env file!")
    exit(1)

# 4. Initialize the modern Google GenAI Client
client = genai.Client(api_key=api_key)

print(" Gemini Agent Initialized! Type 'quit' or 'exit' to stop.\n")

# 5. Create a stateful chat session using a supported model
config = types.GenerateContentConfig(
    system_instruction="You are a helpful, witty, and intelligent AI assistant."
)
chat = client.chats.create(model="gemini-2.5-flash", config=config)

# 6. Start the conversation loop
while True:
    user_input = input("You: ")
    
    if user_input.lower() in ['quit', 'exit']:
        print(" Goodbye!")
        break
        
    if not user_input.strip():
        continue

    try:
        # Send the message; history is handled internally by the chat object
        response = chat.send_message(user_input)
        print(f"\nAgent: {response.text}\n")

    except Exception as e:
        print(f"\n  An error occurred: {e}\n")