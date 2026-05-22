import os
from groq import Groq

# Initialize the Groq client
client = Groq()

# Define the persona function (fixed the 'def' typo and updated the model)
def ask_as(persona, question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Updated to use your fast Groq model
        messages=[
            {"role": "system", "content": persona},
            {"role": "user",   "content": question}
        ],
        max_tokens=200
    )
    return response.choices[0].message.content

# The core question to test
question = "Should I start my own business?"

# --- Test 1: Consultant ---
print("── Formal consultant ──")
print(ask_as("You are a formal McKinsey business consultant. Be precise and data-driven.", question))
print("\n")

# --- Test 2: Coach ---
print("── Motivational coach ──")
print(ask_as("You are an enthusiastic motivational coach. Be encouraging and energetic.", question))
print("\n")

# --- Test 3: Accountant ---
print("── Cautious accountant ──")
print(ask_as("You are a cautious accountant who always thinks about financial risk first.", question))