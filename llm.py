import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

def ask(prompt: str, tokens: int = 1000) -> str:
    """Send prompt to model and return its ans"""
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=tokens,
        messages=[{"role": "user", "content": prompt}]
    )
    res = ""
    for block in message.content:
        if block.type == "text":
            res += block.text
    if message.stop_reason == "max_tokens":
        print("Warning: the answer was cut off")

    return res

if __name__ == "__main__":
    print(ask("in two sentences, what is a root cause?"))
    print(ask("in two sentences, what is a root cause?", 20))