# CE StudyMate – AI-Powered Computer Engineering Study Assistant

CE StudyMate is a domain-specific AI study assistant built using Python, Streamlit and Google's Gemini API. It is designed to help Computer Engineering students understand technical concepts, practice questions, evaluate answers and prepare for university examinations.

The application provides an interactive chatbot through both a command-line interface (CLI) and a graphical web interface. It supports conversational context, AI-generated explanations, conversation summarization, token estimation and error handling.

**Live Demo:** [Launch CE StudyMate](https://cestudymate.streamlit.app)

## Features

- **AI-Powered Learning:** Explains Computer Engineering concepts in simple language.
- **Concept Explanation:** Uses reusable prompt templates to explain technical topics.
- **Practice Questions:** Generates topic-based questions at different difficulty levels.
- **Answer Evaluation:** Provides feedback on student answers.
- **Conversation History:** Maintains recent conversation context.
- **Streaming Responses:** Supports streaming AI responses through the CLI/backend.
- **Interactive Web Interface:** Provides a graphical study environment built with Streamlit.
- **Light Theme UI:** Features an off-white and light-grey interface with a three-column layout.
- **Subject Selection:** Allows students to select subjects such as DBMS, Operating Systems, Computer Networks and Java.
- **Conversation Summarization:** Generates AI-powered summaries of previous discussions.
- **Token Estimation:** Estimates conversation token usage.
- **Automatic Error Handling:** Handles API failures with retry logic and exponential backoff.
- **Interactive CLI:** Provides commands for managing chatbot interactions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| Google Gemini API | AI-powered responses |
| Google GenAI SDK (`google-genai`) | Gemini API integration |
| Streamlit | Graphical web interface |
| python-dotenv | Environment variable management |

## Project Structure

```text
CE-StudyMate/
│
├── app.py
├── main.py
├── chatbot.py
├── prompts.py
├── config.py
├── conversation.py
│
├── test_chatbot.py
├── test_conversation.py
├── test_prompts.py
├── test_tokens.py
├── test_functional.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CE-StudyMate
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=your_available_gemini_model
```

Replace the model placeholder with a model available to your API key.

**Important:** Never upload your actual `.env` file or expose your Gemini API key on GitHub.

### 5. Run the application

CE StudyMate supports two ways of interacting with the chatbot.

**Option A: Command-Line Interface**

```bash
python main.py
```

**Option B: Streamlit Web Interface**

```bash
python -m streamlit run app.py
```

The Streamlit application opens in your default browser.

## Web Interface

The Streamlit frontend provides a simple and organized study environment.

Main interface components:

- **Workspace:** Select the Computer Engineering subject you want to study.
- **Learning Space:** Interact with the AI chatbot and explore suggested topics.
- **Study Insights:** View message count and estimated token usage.
- **Study Tools:** Generate summaries of previous conversations.
- **Study Tips:** Display learning suggestions.

## Available CLI Commands

| Command | Description |
|---|---|
| `/help` | Display available commands |
| `/clear` | Clear conversation history |
| `/summary` | Display message count, estimated token usage and AI-generated conversation summary |
| `/quit` | Exit the chatbot |

## Example Usage

```text
CE STUDYMATE

You: Explain DBMS in simple language.

CE StudyMate:
A Database Management System (DBMS) is software
used to store, manage, and retrieve data efficiently.

You: Explain its advantages.

CE StudyMate:
[Context-aware explanation of DBMS advantages]

You: /summary

[Conversation statistics and AI-generated summary]
```

## Testing

The project includes individual test scripts for different components.

```bash
python test_prompts.py
python test_conversation.py
python test_chatbot.py
python test_tokens.py
python test_functional.py
```

The functional tests verify prompt generation, conversation storage, message trimming and clearing history.

The chatbot test requires a valid Gemini API connection.

## Error Handling

The application includes:

- API key validation.
- Empty input validation.
- Retry handling for temporary API failures.
- Exponential backoff between retry attempts.
- Error messages for unsuccessful API requests.

## Limitations

- Requires an active internet connection.
- Requires a valid Gemini API key.
- Token usage is estimated rather than measured exactly.
- Conversation history is maintained in memory and is not persisted after application exit.
- API availability and usage limits depend on the selected Gemini model and account.

## Future Improvements

- Add support for PDF notes and document-based question answering.
- Implement persistent conversation storage.
- Add subject-wise learning modes.
- Introduce quizzes with performance tracking.

## Learning Outcomes

Through this project, I explored:

- Integrating a generative AI API into a Python application.
- Designing reusable system prompts and prompt templates.
- Managing conversational context.
- Implementing streaming responses.
- Handling API errors and retries.
- Estimating token usage and managing API costs.
- Building an interactive command-line application.
- Developing a graphical interface using Streamlit.
- Integrating a backend chatbot with a web-based frontend.

---

**Project:** CE StudyMate  
**Category:** Artificial Intelligence / Python Application Development  
**API:** Google Gemini API  
**Frontend:** Streamlit  
**Language:** Python 3.11
