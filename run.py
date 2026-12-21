import json

import anthropic

CLEAR="""Sort this customer support message into one category: 
billing, bug, account, or feature request. 

Answer with only the category."""

client = anthropic.Anthropic()

with open("messages.json") as f:
    messages = json.load(f)

score = 0

for message in messages:
    response = client.messages.create(
        model = "claude-haiku-5-5",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": f"{CLEAR}\n\n{message['text']}"}
        ],
    )

    for block in response.content:
        if block.type == "text":
            answer = block.text.strip().lower()
            print(message["id"], message["category"], "|",  answer)
            if answer == message["category"]:
                score+= 1

print("Score:", score, "out of", len(messages))