import os
from groq import Groq

# Initialize the Groq client (securely pulling from your background env)
client = Groq()

# The conversation history list — starts with the system persona
messages = [
    {"role": "system", "content": "You are a helpful AI assistant with excellent memory. Always remember what the user tells you."}
]

def chat(user_input):
    # 1. Add user message to history
    messages.append({"role": "user", "content": user_input})

    # 2. Send the FULL history every time to Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    reply = response.choices[0].message.content

    # 3. Add AI reply to history too so it remembers next time
    messages.append({"role": "assistant", "content": reply})
    return reply

# --- Active Chat Loop ---
print("Chat started. Type 'quit' to stop.\n")

while True:
    try:
        user = input("You: ")
        if user.lower() == "quit":
            print("Goodbye!")
            break
        
        # Get the response and print it
        ai_reply = chat(user)
        print(f"AI: {ai_reply}\n")
        
    except KeyboardInterrupt:
        # This handles it cleanly if you press Ctrl+C to exit
        print("\nGoodbye!")
        break