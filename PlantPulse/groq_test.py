print("STARTING GROQ TEST")

import os

from groq import Groq

# Set GROQ_API_KEY in your environment first
client = Groq(
    api_key=os.environ["GROQ_API_KEY"]
)

print("CLIENT CREATED")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": "What causes yellow leaves in indoor plants?"
        }
    ],
    temperature=0.3,
    max_tokens=300
)

print("\n===== GROQ RESPONSE =====\n")
print(response.choices[0].message.content)
