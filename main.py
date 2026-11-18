
# main.py

from chatbot import StudyChatbot



def show_commands():
    commands = [
        ("/help", "Show available commands"),
        ("/clear", "Clear conversation history"),
        ("/summary", "Summarize conversation"),
        ("/quit", "Exit chatbot")
    ]

    print("\nAvailable Commands:")

    for command, description in commands:
        print(f"  {command:<10} - {description}")


def display_welcome():
    print("\n" + "=" * 50)
    print("          CE STUDYMATE")
    print("   Your Computer Engineering AI Tutor")
    print("=" * 50)

    show_commands()

    print("\nType your question to start learning!")
    print("=" * 50)



def main():

    bot = StudyChatbot()

    display_welcome()

    while True:

        try:
            user_input = input("\nYou: ").strip()

            # Validate empty input
            if not user_input:
                print("Please enter a question.")
                continue

            # Handle commands
            if user_input.lower() == "/quit":
                print("\nThank you for using CE StudyMate!")
                break

            elif user_input.lower() == "/help":
                show_commands()
                continue

            elif user_input.lower() == "/clear":
                bot.clear_conversation()
                continue

            elif user_input.lower() == "/summary":

                print("\n===== USAGE SUMMARY =====")

                message_count = bot.conversation.get_message_count()
                token_count = bot.conversation.estimate_tokens()

                print(f"Total Messages: {message_count}")
                print(f"Estimated Tokens: {token_count}")

                print("\n===== AI CONVERSATION SUMMARY =====")

                bot.summarize_conversation()

                continue

            # Generate AI response
            bot.generate_response(user_input)

        except KeyboardInterrupt:
            print("\n\nChatbot interrupted. Goodbye!")
            break

        except Exception as error:
            print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()
