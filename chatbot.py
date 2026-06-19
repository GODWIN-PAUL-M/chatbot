from ollama import chat

while True:
    user_message = input("dude: ")

    if user_message.lower() == "bye":
        print("bot: goodbye dude")
        break

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    print("bot:", response.message.content)