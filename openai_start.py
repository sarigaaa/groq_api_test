import os
from groq import Groq

# Initialize the client using your new Groq key
client = Groq( )

# Make the call using a free, blazing-fast model on Groq
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile", # One of Groq's best free models
    messages=[
        {"role": "system",  "content": "You are a helpful assistant."},
        {"role": "user",    "content": "Explain what an API is in 2 simple sentences."}
    ]
)

# Extract and print the reply text
reply = response.choices[0].message.content
print(reply)