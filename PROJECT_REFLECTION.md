# Project Reflection – CE StudyMate

## 1. Prompt Design

While developing CE StudyMate, I learned how important prompt engineering is for controlling AI responses. I created a system prompt to define the chatbot's role, target users, tone, and behavior. I also implemented reusable prompt templates for concept explanations, practice questions, and answer evaluation. These templates help generate structured and student-friendly responses.

## 2. Conversation State Management

I implemented a `ConversationManager` class to maintain recent user and assistant messages. It stores conversation history, limits the number of messages to prevent unlimited growth, and supports clearing the conversation. This allows the chatbot to understand follow-up questions and maintain context during interactions.

## 3. API Cost Awareness

I implemented approximate token estimation to monitor conversation size and understand potential API usage. I also added automatic retry logic with exponential backoff to handle temporary API failures. These features helped me understand the importance of managing API requests, monitoring usage, and avoiding unnecessary calls.

## Conclusion

Developing CE StudyMate helped me gain practical experience in Python application development, Gemini API integration, prompt engineering, conversation management, streaming responses, and error handling. It also improved my understanding of building reliable AI-powered applications.
