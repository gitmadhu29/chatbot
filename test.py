import os
from dotenv import load_dotenv
from groq import Groq

# Load the key from the .env file
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [
    {"role": "system", "content": "You are a helpful, friendly assistant."}
]

print("🤖 Chatbot is ready! Type 'quit' to exit.")

while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() in ['quit', 'exit']:
        print("Goodbye!")
        break
        
    messages.append({"role": "user", "content": user_input})
    
    chat_completion = client.chat.completions.create(
        messages=messages,
        model="llama-3.1-8b-instant",
    )
    
    reply = chat_completion.choices[0].message.content
    print(f"Bot: {reply}")
    
    messages.append({"role": "assistant", "content": reply})
