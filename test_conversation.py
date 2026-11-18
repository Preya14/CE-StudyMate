
from conversation import ConversationManager

chat = ConversationManager(max_messages=4)

# Add messages
chat.add_message("user", "What is DBMS?")
chat.add_message("model", "DBMS stands for Database Management System.")

chat.add_message("user", "Explain normalization.")
chat.add_message("model", "Normalization reduces data redundancy.")

# Display history
print("Conversation History:")
for message in chat.get_history():
    print(message["role"], ":", message["parts"][0]["text"])

# Display message count
print("\nMessage Count:", chat.get_message_count())

# Test trimming
chat.add_message("user", "What is 1NF?")
chat.add_message("model", "1NF ensures atomic values.")

print("\nAfter trimming:")
print("Message Count:", chat.get_message_count())

# Test clearing
chat.clear_history()

print("\nAfter clearing:")
print("Message Count:", chat.get_message_count())
