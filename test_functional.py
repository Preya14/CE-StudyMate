
from conversation import ConversationManager
from prompts import (
    concept_prompt,
    practice_prompt,
    feedback_prompt
)


def test_conversation():
    chat = ConversationManager(max_messages=4)

    chat.add_message("user", "What is DBMS?")
    chat.add_message("model", "DBMS manages databases.")

    assert chat.get_message_count() == 2

    chat.add_message("user", "Explain normalization.")
    chat.add_message("model", "Normalization reduces redundancy.")

    assert chat.get_message_count() == 4

    chat.add_message("user", "What is 1NF?")

    assert chat.get_message_count() == 4

    chat.clear_history()

    assert chat.get_message_count() == 0

    print("Conversation tests: PASSED")


def test_prompts():
    assert "DBMS" in concept_prompt("DBMS")
    assert "DBMS" in practice_prompt("DBMS")

    assert "Student's Answer" in feedback_prompt(
        "What is DBMS?",
        "Software to manage databases"
    )

    print("Prompt tests: PASSED")


if __name__ == "__main__":
    test_conversation()
    test_prompts()

    print("\nAll functional tests passed!")
