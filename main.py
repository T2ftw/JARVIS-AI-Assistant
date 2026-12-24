from command_processor import process_command

print("Welcome Sir,What can I assist you with today ?")

while True:
    user_input = input("You: ")
    if user_input.lower().strip() == "exit":
        print("JARVIS: Goodbye, sir!")
        break

    process_command(user_input)


