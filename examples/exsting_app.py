from openai import OpenAI

# The only change needed to put the PII firewall in front of the AI:
client = OpenAI(base_url="http://localhost:8000/v1", api_key="not-needed-yet")

response = client.chat.completions.create(
    model="demo",
    messages=[
        {"role": "system", "content": "You are a helpful bank assistant."},
        {"role": "user", "content": "My number is 98765 43210 and PAN ABCPK1234D. Update my KYC."},
    ],
)

print(response.choices[0].message.content)