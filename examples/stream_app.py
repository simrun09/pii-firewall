from openai import OpenAI

client = OpenAI(base_url="http://localhost:8001/v1", api_key="not-needed")

stream = client.chat.completions.create(
    model="demo",
    stream=True,
    messages=[{"role": "user", "content": "Call <PHONE_1> or mail <EMAIL_1> now"}],
)

for chunk in stream:
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="|", flush=True)
print()