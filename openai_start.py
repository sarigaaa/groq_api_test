import os
from groq import Groq

# Initialize the Groq client (securely reading from your background environment)
client = Groq()

def generate_ad(product, audience, platform, tone):
    prompt = f"""Write a {platform} ad for the following:
Product: {product}
Target audience: {audience}
Tone: {tone}

Include:
- Headline (max 10 words)
- Body copy (2-3 sentences)
- Call to action
- 5 relevant hashtags

Format each section clearly with a label."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # Using your fast Groq engine
        messages=[
            {"role": "system", "content": "You are an expert digital marketing copywriter with 10 years experience."},
            {"role": "user",   "content": prompt}
        ],
        temperature=0.8
    )
    return response.choices[0].message.content

# Test with 3 products
products = [
    ("Protein shake", "gym beginners 20-30", "Instagram", "motivational"),
    ("Online Arabic course", "expats in UAE", "LinkedIn", "professional"),
    ("Luxury watch", "high income professionals", "Instagram", "sophisticated"),
]

# Write out the results into a text file
with open("ads_output.txt", "w") as f:
    for product, audience, platform, tone in products:
        ad = generate_ad(product, audience, platform, tone)
        f.write(f"\n{'='*50}\n{product} — {platform}\n{'='*50}\n{ad}\n")
        print(f"Generated ad for: {product}")

print("\nAll ads saved to ads_output.txt")