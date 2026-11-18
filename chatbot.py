
# chatbot.py

import time

from config import client, MODEL
from prompts import SYSTEM_PROMPT
from conversation import ConversationManager


class StudyChatbot:

    def __init__(self):
        self.conversation = ConversationManager(max_messages=12)

    def generate_response(self, user_message):
        """
        Generate a streaming response with automatic retries.
        """

        self.conversation.add_message("user", user_message)

        max_retries = 3

        retryable_errors = (
            "429", "500", "502", "503", "504",
            "UNAVAILABLE", "RESOURCE_EXHAUSTED",
            "TIMEOUT", "timed out"
        )

        for attempt in range(max_retries):

            try:
                response_text = ""

                print("\nCE StudyMate: ", end="", flush=True)

                for chunk in client.models.generate_content_stream(
                    model=MODEL,
                    contents=self.conversation.get_history(),
                    config={
                        "system_instruction": SYSTEM_PROMPT,
                        "temperature": 0.7,
                        "max_output_tokens": 2048
                    }
                ):

                    if chunk.text:
                        print(chunk.text, end="", flush=True)
                        response_text += chunk.text

                print("\n")

                if not response_text.strip():
                    raise ValueError("Empty response received from Gemini.")

                # Save assistant response
                self.conversation.add_message(
                    "model", response_text
                )

                return response_text

            except Exception as error:

                error_message = str(error)

                # Detect exhausted daily quota
                if (
                    "per day limit exceeded" in error_message.lower()
                    or "free_tier_requests" in error_message.lower()
                ):
                    print("\nGemini API daily quota exhausted.")
                    print("Please check your API usage or try again after reset.")

                    self.conversation.history.pop()
                    return None

                is_retryable = any(
                    code in error_message
                    for code in retryable_errors
                )

                if is_retryable and attempt < max_retries - 1:

                    delay = 2 ** attempt

                    print(
                        f"\nTemporary API error. "
                        f"Retrying in {delay} seconds..."
                    )

                    time.sleep(delay)

                else:

                    print("\nUnable to generate response.")
                    print("Error:", error_message)

                    # Remove failed user message
                    if self.conversation.history:
                        self.conversation.history.pop()

                    return None

    def clear_conversation(self):
        """
        Clear conversation history.
        """

        self.conversation.clear_history()

        print("Conversation cleared successfully.")


    
    def summarize_conversation(self):
        """
        Generate conversation summary with automatic retries.
        """

        history = self.conversation.get_history()

        if not history:
            print("\nNo conversation available to summarize.")
            return None

        transcript = ""

        for message in history:
            role = message["role"]
            text = message["parts"][0]["text"]

            speaker = "Student" if role == "user" else "CE StudyMate"

            transcript += f"{speaker}: {text}\n\n"

        summary_prompt = f"""
        Summarize the following study conversation.

        Include:
        1. Topics discussed
        2. Important concepts explained
        3. Key points to remember
        4. Topics for further study

        Keep the summary concise and easy to understand.

        Conversation:
        {transcript}
        """

        max_retries = 3

        for attempt in range(max_retries):

            try:
                print("\nGenerating conversation summary...")

                response = client.models.generate_content(
                    model=MODEL,
                    contents=summary_prompt
                )

                if not response.text:
                    raise ValueError("Empty summary received.")

                print("\n===== CONVERSATION SUMMARY =====\n")
                print(response.text)
                print("\n================================")

                return response.text

            except Exception as error:

                error_message = str(error)

                retryable = any(code in error_message for code in (
                    "429", "500", "502", "503", "504",
                    "UNAVAILABLE", "RESOURCE_EXHAUSTED",
                    "TIMEOUT", "timed out"
                ))

                if retryable and attempt < max_retries - 1:

                    delay = 2 ** attempt

                    print(
                        f"\nTemporary API error. "
                        f"Retrying in {delay} seconds..."
                    )

                    time.sleep(delay)

                else:
                    print("\nUnable to generate summary.")
                    print("Error:", error_message)
                    return None
