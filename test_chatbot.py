
from chatbot import StudyChatbot

bot = StudyChatbot()

print("===== CE StudyMate Test =====")

bot.generate_response(
    "Explain DBMS in simple language."
)

bot.generate_response(
    "What are its advantages?"
)
