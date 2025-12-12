# simple rule-based chatbot for demo purposes.

RULES = {
    "hello": "Hello! I'm a small bot.",
    "how are you": "I am a simple bot, doing fine.",
    "what is your name": "You can call me JuniorBot.",
    "help": "Try greetings like 'hello' or ask 'how are you'."
}

def respond(text):
    t = text.lower()
    for k, v in RULES.items():
        if k in t:
            return v
    return "Sorry, I don't know how to answer that."

if __name__ == "__main__":
    print("Type 'exit' to stop.")
    while True:
        msg = input("You: ").strip()
        if msg.lower() in ("exit", "quit"):
            break
        print("Bot:", respond(msg))