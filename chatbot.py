def chatbot():
    print("Hello! I am a simple chatbot. Type 'exit' to end the chat.")
    
    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Chatbot: Goodbye! Have a nice day 😊")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hi there! How can I help you?")

        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm doing great! How about you?")

        elif "your name" in user_input:
            print("Chatbot: I am a simple rule-based chatbot made in Python.")

        elif "help" in user_input:
            print("Chatbot: Sure! You can ask me about my name, how I am doing, or just say hello.")

        else:
            print("Chatbot: Sorry, I don't understand that. Try asking something else!")

if __name__ == "__main__":
    chatbot()
