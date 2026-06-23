print("STARTING GROQ TEST")

from groq import Groq

# Paste your NEW Groq API key below
client = Groq(
    api_key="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"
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