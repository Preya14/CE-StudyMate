
from conversation import ConversationManager

chat = ConversationManager()

chat.add_message(
    "user",
    "What is Database Management System?"
)

chat.add_message(
    "model",
    "A DBMS is software used to manage databases."
)

print("Token Usage Test")
print("----------------")

print("Total Messages:", chat.get_message_count())

tokens = chat.display_token_usage()

print("Estimated Tokens:", tokens)
