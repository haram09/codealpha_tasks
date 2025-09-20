# ---------------------------
# 🎯 Simple Rule-Based Chatbot
# ---------------------------

def chatbot_reply(user_input):
    """Function that takes user message and returns a reply."""
    user_input = user_input.lower()  # make input lowercase for easy matching

    if user_input == "hello":
        return "Hi there! 👋"
    elif user_input == "how are you":
        return "I'm doing great, thanks for asking! 😊"
    elif user_input == "bye":
        return "Goodbye! Have a great day! 👋"
    else:
        return "Sorry, I don't understand that. 🤔"

# ---------------------------
# 🎯 Main Chat Loop
# ---------------------------
print("🤖 Chatbot: Hello! Type 'bye' to exit the chat.")

while True:
    user_message = input("You: ")

    # Get chatbot reply
    reply = chatbot_reply(user_message)
    print("🤖 Chatbot:", reply)

    # Exit if user says bye
    if user_message.lower() == "bye":
        break