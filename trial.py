from groq import Groq

client = Groq(api_key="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")

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": "say hello"}]
)

print(response.choices[0].message.content)