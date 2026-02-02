import ollama

messages = [
    {"role": "system", "content": "You are a helpful AI assistant."}
]

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Bot: Bye 👋")
        break

    messages.append({"role": "user", "content": user})

    response = ollama.chat(
        model="llama3.2",
        messages=messages
    )

    bot_reply = response["message"]["content"]
    messages.append({"role": "assistant", "content": bot_reply})

    print("Bot:", bot_reply)
