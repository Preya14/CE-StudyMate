# 🎓 CE StudyMate — AI-Powered Computer Engineering Study Assistant

![Python](https://img.shields.io/badge/Python-3.11-3b719f?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_UI-d96b6b?style=flat-square&logo=streamlit&logoColor=white)
![Gemini API](https://img.shields.io/badge/Google_Gemini-GenAI_SDK-5b9bd5?style=flat-square&logo=googlegemini&logoColor=white)

**CE StudyMate** is a domain-specific AI study assistant built with **Python 3.11**, **Streamlit**, and the **Google GenAI SDK (`google-genai`)**. Designed for Computer Engineering students preparing for university exams, it explains technical concepts, generates practice questions, evaluates answers, and summarizes study sessions through both a web interface and a CLI.

🌐 **Live Demo:** [Launch CE StudyMate](https://cestudymate.streamlit.app)

---

## ✨ Features

- **Concept Explanations & Prompt Templates:** Explains core Computer Engineering subjects (DBMS, Operating Systems, Computer Networks, Java) using structured prompt templates.
- **Practice Questions & Answer Evaluation:** Generates topic-based questions across difficulty levels and provides feedback on student responses.
- **Dual Interface (Streamlit Web UI & CLI):** Includes a light-themed three-column Streamlit workspace (`app.py`) and a streaming command-line chatbot (`main.py`).
- **Context-Aware Memory & Summarization:** Maintains conversation history across follow-up questions and generates AI summaries of study sessions.
- **Token Usage Estimation:** Tracks message count and estimates token consumption in real time.
- **Resilient API Handling:** Validates API keys and inputs while handling transient API failures with retry logic and exponential backoff.

---

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.11** | Core application logic, CLI, and test suite |
| **Google GenAI SDK (`google-genai`)** | Gemini API integration and response streaming |
| **Streamlit** | Graphical web interface |
| **python-dotenv** | Environment variable management |

---

## 📂 Project Structure

```text
CE-StudyMate/
├── app.py                  # Streamlit web application
├── main.py                 # Interactive CLI entry point
├── chatbot.py              # Gemini API client, streaming & retry logic
├── prompts.py              # System prompts & reusable templates
├── config.py               # Environment & API key loader
├── conversation.py         # In-memory history & token estimation
├── test_*.py               # Unit and functional test suite
├── .env.example            # Environment variable template
├── .gitignore              # Excludes .env, venv, and cache files
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 💻 Local Setup

### 1. Clone & Create Virtual Environment
```bash
git clone [https://github.com/Preya14/CE-StudyMate.git](https://github.com/Preya14/CE-StudyMate.git)
cd CE-StudyMate
python -m venv venv
```

Activate the virtual environment:
* **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
* **macOS / Linux:** `source venv/bin/activate`

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the project root (refer to `.env.example`) with your [Google AI Studio](https://aistudio.google.com/) API key:
```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=your_available_gemini_model
```

---

## 🚀 Usage

### Web Interface (Streamlit)
```bash
python -m streamlit run app.py
```
* **Workspace:** Choose a subject (*DBMS, Operating Systems, Computer Networks, Java*).
* **Learning Space:** Ask questions and explore suggested topics.
* **Study Insights & Tools:** View message count, estimated tokens, and generate conversation summaries.

### Command-Line Interface (CLI)
```bash
python main.py
```

| Command | Description |
| :--- | :--- |
| `/help` | Show available commands |
| `/clear` | Clear conversation history |
| `/summary` | View message stats, token estimate, and AI summary |
| `/quit` | Exit the chatbot |

---

## 🧪 Testing

```bash
python test_prompts.py
python test_conversation.py
python test_tokens.py
python test_functional.py
python test_chatbot.py      # Requires a valid GEMINI_API_KEY
```

---

## 🗺️ Future Improvements

- **PDF & Notes Q&A:** Upload syllabus PDFs or lecture notes for document-grounded study sessions.
- **Persistent Sessions:** Save and reload past study conversations across restarts.
- **Interactive Quiz Mode:** Timed subject-wise quizzes with score tracking.

---

## 👩‍💻 Author

**Preya Gajjar**  
[GitHub](https://github.com/Preya14) • [LinkedIn](https://www.linkedin.com/in/preya-gajjar-56733b327/)
