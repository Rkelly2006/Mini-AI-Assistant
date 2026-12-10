import os
import json
from urllib.request import Request, urlopen

API_KEY = os.getenv("OPENROUTER_API_KEY")

GREEN = "\033[92m"
RESET = "\033[0m"

print("\n ROWLAND AI ASSISTANT")
print("Type 'exit' to quit.\n")

while True:
    question = input("You >")

    if question.lower() == "exit":
        break

    request = Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps({
            "model": "openrouter/free",
            "messages": [{"role": "user", "content": question}],
        }).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urlopen(request) as result:
        response = json.loads(result.read().decode("utf-8"))

    print("\nAI >", GREEN + response["choices"][0]["message"]["content"] + RESET)