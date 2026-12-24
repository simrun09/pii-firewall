import httpx

FIREWALL = "http://localhost:8000/v1/chat/completions"
FAKE_AI_RECEIVED = "http://localhost:8001/received"

print("Type a message and press Enter. Press Enter on an empty line to stop.")

while True:
    message = input("\nType a message: ")
    if message == "":
        break

    reply = httpx.post(
        FIREWALL,
        json={"model": "demo", "messages": [{"role": "user", "content": message}]},
    ).json()
    ai_saw = httpx.get(FAKE_AI_RECEIVED).json()[-1]["messages"][-1]["content"]

    print("1. You sent:        ", message)
    print("2. The AI received: ", ai_saw)
    print("3. You got back:    ", reply["choices"][0]["message"]["content"])