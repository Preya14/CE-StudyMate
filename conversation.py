
# conversation.py

class ConversationManager:

    def __init__(self, max_messages=12):
        self.history = []
        self.max_messages = max_messages

    def add_message(self, role, message):
        """
        Add a user or assistant message to history.
        """

        if role not in ("user", "model"):
            raise ValueError("Role must be 'user' or 'model'.")

        self.history.append({
            "role": role,
            "parts": [{"text": message}]
        })

        self.trim_history()

    def get_history(self):
        """
        Return conversation history.
        """
        return self.history.copy()

    def trim_history(self):
        """
        Keep only the most recent messages.
        """

        if len(self.history) > self.max_messages:
            self.history = self.history[-self.max_messages:]

    def clear_history(self):
        """
        Clear all conversation messages.
        """
        self.history.clear()

    def get_message_count(self):
        """
        Return total messages stored.
        """
        return len(self.history)

    def estimate_tokens(self):
        """
        Estimate tokens used by conversation history.

        This is an approximation, not an exact API count.
        """

        total_characters = 0

        for message in self.history:
            for part in message.get("parts", []):
                total_characters += len(part.get("text", ""))

        estimated_tokens = total_characters // 4

        return estimated_tokens


    def display_token_usage(self):
        """
        Display estimated conversation token usage.
        """

        tokens = self.estimate_tokens()

        print(f"Estimated conversation tokens: {tokens}")

        return tokens

