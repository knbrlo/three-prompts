import json

import anthropic

CLEAR="""Sort this customer support message into one category: 
billing, bug, account, or feature request. 

Answer with only the category."""

client = anthropic.Anthropic()

with open("messages.json") as f:
    messages = json.load(f)

first = messages[0]

response = client.messages.create(
    model = "claude-haiku-5-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": f"{CLEAR}\n\n{first['text']}"}
    ],
)

print("Message:", first["text"])
print("Stop reason:", response.stop_reason)

for block in response.content:
    if block.type == "text":
        print("Answer:", block.text)