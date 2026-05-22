import os
from groq import Groq

# Initialize the client
client = Groq()

# Define the "ask" function so your tests work perfectly
def ask(prompt_text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt_text}
        ]
    )
    return response.choices[0].message.content

# --- Your Tests ---

# Test 1 — simple explanation
print("--- Test 1 ---")
print(ask("Explain machine learning in 2 sentences for a 10 year old"))
print("\n")

# Test 2 — generate content
print("--- Test 2 ---")
print(ask("Write 3 Instagram captions for a coffee shop"))
print("\n")

# Test 3 — analyse
print("--- Test 3 ---")
print(ask("List 5 reasons why Dubai is good for tech startups"))