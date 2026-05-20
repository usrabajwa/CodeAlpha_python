# Task 4: Basic Chatbot

def chatbot(user_input):
    user_input = user_input.lower().strip()
    
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand that."

# Main loop
print("Chatbot is ready! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("ChatBot:", response)
    
    if user_input.lower().strip() == "bye":
        break