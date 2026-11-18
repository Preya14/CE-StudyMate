
import streamlit as st
import html
from chatbot import StudyChatbot


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="CE StudyMate",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# 2. SESSION STATE
# ==================================================

if "bot" not in st.session_state:
    st.session_state.bot = StudyChatbot()

if "subject" not in st.session_state:
    st.session_state.subject = "General"

if "summary_result" not in st.session_state:
    st.session_state.summary_result = None

if "ui_notice" not in st.session_state:
    st.session_state.ui_notice = None

if "summary_notice" not in st.session_state:
    st.session_state.summary_notice = None

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

bot = st.session_state.bot


# ==================================================
# 3. LIGHT THEME
# ==================================================

C = {
    "bg": "#F4F5F7",
    "surface": "#FFFFFF",
    "surface2": "#ECEFF3",
    "border": "#E0E4EA",
    "text": "#263247",
    "muted": "#778397",
    "primary": "#4055B5",
    "primary_bg": "#EEF1FF",
    "input": "#FFFFFF",
    "notice": "#FFF8E9",
    "notice_text": "#805B17",
    "error": "#FFF1F1",
    "error_text": "#A33A3A",
}


# ==================================================
# 4. GLOBAL CSS
# ==================================================

st.html(f"""
<style>

    /* Main application */

    .stApp {{
        background-color: {C["bg"]} !important;
        color: {C["text"]} !important;
    }}

    .block-container {{
        max-width: 1600px;
        padding-top: 2rem;
        padding-bottom: 3rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }}

    header[data-testid="stHeader"] {{
        background: transparent;
        height: 3.5rem;
    }}

    /* Typography */

    h1, h2, h3, h4, h5, h6, p, label {{
        color: {C["text"]};
    }}

    h1 {{
        font-size: 2rem;
        font-weight: 750;
    }}

    h2 {{
        font-size: 1.25rem;
        font-weight: 700;
    }}

    h3 {{
        font-size: 1.05rem;
        font-weight: 700;
    }}

    [data-testid="stCaptionContainer"] p {{
        color: {C["muted"]} !important;
    }}

    /* Markdown text */

    .stMarkdown,
    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown li p,
    .stMarkdown span,
    .stMarkdown strong,
    .stMarkdown em,
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li,
    [data-testid="stChatMessage"] li p,
    [data-testid="stChatMessage"] span,
    [data-testid="stChatMessage"] strong,
    [data-testid="stChatMessage"] em {{
        color: {C["text"]} !important;
    }}

    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    [data-testid="stChatMessage"] h1,
    [data-testid="stChatMessage"] h2,
    [data-testid="stChatMessage"] h3 {{
        color: {C["text"]} !important;
    }}

    /* Cards */

    .study-card {{
        background: {C["surface"]};
        border: 1px solid {C["border"]};
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 16px;
        box-shadow: 0 5px 18px rgba(30, 50, 90, 0.035);
    }}

    .welcome-card {{
        background: {C["surface"]};
        border: 1px solid {C["border"]};
        border-radius: 18px;
        padding: 30px 24px;
        text-align: center;
        margin-bottom: 20px;
    }}

    .eyebrow {{
        color: {C["muted"]};
        font-size: 11px;
        font-weight: 750;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }}

    .welcome-title {{
        color: {C["text"]};
        font-size: 25px;
        font-weight: 750;
        margin: 0 0 10px 0;
    }}

    .welcome-subtitle {{
        color: {C["muted"]};
        font-size: 14px;
        line-height: 1.7;
        margin: 0;
    }}

    /* Statistics */

    .stat-label {{
        color: {C["muted"]};
        font-size: 10px;
        font-weight: 750;
        letter-spacing: 1.2px;
        text-transform: uppercase;
    }}

    .stat-value {{
        color: {C["primary"]};
        font-size: 27px;
        font-weight: 750;
        margin-top: 12px;
    }}

    /* Subject */

    .subject-value {{
        background: {C["surface2"]};
        border: 1px solid {C["border"]};
        border-radius: 11px;
        padding: 17px;
        color: {C["primary"]};
        font-weight: 650;
    }}

    /* Study tip */

    .study-tip {{
        background: {C["surface"]};
        border: 1px solid {C["border"]};
        border-radius: 15px;
        padding: 19px;
        color: {C["text"]};
        line-height: 1.7;
        font-size: 13px;
    }}

    .study-tip p {{
        color: {C["text"]} !important;
    }}

    .small-muted {{
        color: {C["muted"]};
        font-size: 12px;
        line-height: 1.7;
    }}

    /* Dividers */

    hr {{
        border: none;
        border-top: 1px solid {C["border"]};
        margin: 24px 0;
    }}

    /* Buttons */

    div.stButton > button {{
        background: {C["surface"]} !important;
        color: {C["text"]} !important;
        border: 1px solid {C["border"]} !important;
        border-radius: 10px;
        min-height: 43px;
        font-weight: 550;
    }}

    div.stButton > button:hover {{
        border-color: {C["primary"]} !important;
        color: {C["primary"]} !important;
        background: {C["primary_bg"]} !important;
    }}

    /* Subject dropdown */

    div[data-baseweb="select"] > div {{
        background-color: {C["surface"]} !important;
        border-color: {C["border"]} !important;
        border-radius: 10px;
        color: {C["text"]} !important;
    }}

    /* ==========================================
       CHAT INPUT - SINGLE UNIFORM SURFACE
       ========================================== */

    div[data-testid="stChatInput"] {{
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        border: 1px solid #E0E4EA !important;
        border-radius: 12px !important;
        box-shadow: none !important;
        outline: none !important;
    }}

    /* Remove different backgrounds from inner elements */

    div[data-testid="stChatInput"] div,
    div[data-testid="stChatInput"] div[data-baseweb="textarea"],
    div[data-testid="stChatInput"] textarea {{
        background: transparent !important;
        background-color: transparent !important;
        box-shadow: none !important;
    }}

    /* Typed text */

    div[data-testid="stChatInput"] textarea {{
        color: #263247 !important;
        -webkit-text-fill-color: #263247 !important;
        caret-color: #4055B5 !important;
        opacity: 1 !important;
        border: none !important;
        outline: none !important;
    }}

    /* Placeholder */

    div[data-testid="stChatInput"] textarea::placeholder {{
        color: #778397 !important;
        -webkit-text-fill-color: #778397 !important;
        opacity: 1 !important;
    }}

    /* Send button */

    div[data-testid="stChatInput"] button {{
        background: #F0F2F6 !important;
        color: #4055B5 !important;
        border: none !important;
        border-radius: 9px !important;
        box-shadow: none !important;
    }}

    div[data-testid="stChatInput"] button:hover {{
        background: #E5E9F5 !important;
    }}

    /* Remove focus outlines and unwanted red borders */

    div[data-testid="stChatInput"]:focus-within {{
        border: 1px solid #C7D0E0 !important;
        box-shadow: 0 0 0 2px rgba(64, 85, 181, 0.08) !important;
    }}

    /* Conversation messages */

    div[data-testid="stChatMessage"] {{
        background: {C["surface"]} !important;
        border: 1px solid {C["border"]} !important;
        border-radius: 13px;
        padding: 14px;
        margin-bottom: 12px;
        gap: 0 !important;
    }}

    /* Hide user and assistant avatar emojis */

    div[data-testid="stChatMessage"] [data-testid="stChatMessageAvatar"] {{
        display: none !important;
    }}

    /* Responsive layout */

    @media (max-width: 900px) {{

        .block-container {{
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 1.5rem;
        }}

    }}

</style>
""")


# ==================================================
# 5. HELPER FUNCTIONS
# ==================================================

def render_html(content):
    st.html(content)


def safe_text(value):
    return html.escape(str(value))


def show_stat(label, value):

    render_html(f"""
    <div class="study-card">

        <div class="stat-label">
            {safe_text(label)}
        </div>

        <div class="stat-value">
            {safe_text(value)}
        </div>

    </div>
    """)


def show_notice(message, error=False):

    background = C["error"] if error else C["notice"]
    foreground = C["error_text"] if error else C["notice_text"]

    render_html(f"""
    <div style="
        background:{background};
        color:{foreground};
        border:1px solid {C['border']};
        border-radius:10px;
        padding:13px 16px;
        margin:10px 0;
        font-size:13px;
        line-height:1.6;
    ">
        {safe_text(message)}
    </div>
    """)


# ==================================================
# 6. HEADER
# ==================================================

st.title("CE StudyMate")
st.caption("Computer Engineering Learning Platform")

st.divider()


# ==================================================
# 7. THREE-COLUMN LAYOUT
# ==================================================

left_col, center_col, right_col = st.columns(
    [0.9, 2.55, 0.95],
    gap="large"
)


# ==================================================
# 8. LEFT PANEL
# ==================================================

with left_col:

    st.caption("WORKSPACE")

    render_html("""
    <div class="study-card">

        <h3 style="margin:0 0 8px 0;">
            Learning Space
        </h3>

        <div class="small-muted">
            Select your subject to begin.
        </div>

    </div>
    """)

    st.subheader("Study Subjects")

    subjects = [
        "General",
        "Data Structures & Algorithms",
        "Database Management Systems",
        "Operating Systems",
        "Computer Networks",
        "Java Programming",
        "Computer Organization",
    ]

    selected_subject = st.selectbox(
        "Choose subject",
        subjects,
        index=subjects.index(st.session_state.subject),
        label_visibility="collapsed"
    )

    st.session_state.subject = selected_subject

    st.divider()

    st.subheader("Conversation")

    if st.button("New Conversation", use_container_width=True):

        try:
            bot.clear_conversation()

            st.session_state.summary_result = None
            st.session_state.ui_notice = None
            st.session_state.summary_notice = None
            st.session_state.pending_question = None

            st.rerun()

        except Exception as e:
            st.session_state.ui_notice = str(e)
            st.rerun()

    if st.button("Clear Chat", use_container_width=True):

        try:
            bot.clear_conversation()

            st.session_state.summary_result = None
            st.session_state.ui_notice = None
            st.session_state.summary_notice = None
            st.session_state.pending_question = None

            st.rerun()

        except Exception as e:
            st.session_state.ui_notice = str(e)
            st.rerun()


# ==================================================
# 9. CENTER PANEL
# ==================================================

with center_col:

    st.caption("YOUR LEARNING SPACE")

    render_html("""
    <div class="welcome-card">

        <div class="eyebrow">
            PERSONAL STUDY ASSISTANT
        </div>

        <div class="welcome-title">
            Welcome to CE StudyMate
        </div>

        <p class="welcome-subtitle">
            Understand concepts, solve problems and prepare
            for your Computer Engineering exams.
        </p>

    </div>
    """)

    try:
        history = bot.conversation.get_history()
    except Exception:
        history = []

    if not history:

        render_html("""
        <div class="welcome-card" style="padding:35px 20px;">

            <div class="eyebrow">
                START LEARNING
            </div>

            <h3>
                What would you like to study today?
            </h3>

            <p class="welcome-subtitle">
                Ask a technical question or choose a suggested
                topic to get started.
            </p>

        </div>
        """)

        st.subheader("Explore Topics")

        suggestions = [
            "Explain DBMS with a real-life example",
            "Teach me CPU scheduling algorithms",
            "Compare TCP and UDP",
            "Explain inheritance in Java",
        ]

        for index, question in enumerate(suggestions):

            if st.button(
                question,
                key=f"suggestion_{index}",
                use_container_width=True
            ):

                st.session_state.pending_question = question
                st.rerun()

    else:

        for message in history:

            role = message.get("role", "user")

            display_role = (
                "assistant" if role == "model" else "user"
            )

            parts = message.get("parts", [])

            if isinstance(parts, list) and parts:

                first_part = parts[0]

                if isinstance(first_part, dict):
                    content = first_part.get("text", "")
                else:
                    content = str(first_part)

            else:
                content = str(message.get("content", ""))

            if not content:
                continue

            if (
                display_role == "user"
                and content.startswith(
                    "Answer this question in the context of "
                )
            ):
                content = content.split("\n", 1)[-1]

            with st.chat_message(display_role):
                st.markdown(content)

    # Summary display

    if st.session_state.summary_result:

        st.divider()
        st.subheader("Study Summary")

        st.markdown(st.session_state.summary_result)

    # Notifications

    if st.session_state.summary_notice:
        show_notice(st.session_state.summary_notice)

    if st.session_state.ui_notice:
        show_notice(st.session_state.ui_notice, error=True)

    # Chat input

    user_input = st.chat_input(
        "Ask your Computer Engineering question..."
    )

    question = (
        user_input
        or st.session_state.pending_question
    )

    if question:

        st.session_state.pending_question = None
        st.session_state.ui_notice = None
        st.session_state.summary_result = None

        with st.chat_message("user"):
            st.markdown(question)

        final_question = question

        if st.session_state.subject != "General":

            final_question = (
                f"Answer this question in the context of "
                f"{st.session_state.subject}:\n{question}"
            )

        with st.chat_message("assistant"):

            with st.spinner("Preparing your answer..."):

                try:

                    response = bot.generate_response(final_question)
                    st.markdown(response)

                except Exception as e:

                    st.session_state.ui_notice = str(e)

                    st.error("Unable to generate a response.")
                    st.caption(str(e))

        st.rerun()


# ==================================================
# 10. RIGHT PANEL
# ==================================================

with right_col:

    st.subheader("Study Insights")

    try:
        message_count = bot.conversation.get_message_count()
    except Exception:
        message_count = 0

    try:
        token_count = bot.conversation.estimate_tokens()
    except Exception:
        token_count = 0

    show_stat("Total Messages", message_count)
    show_stat("Estimated Tokens", token_count)

    st.divider()

    st.subheader("Current Subject")

    render_html(f"""
    <div class="subject-value">
        {safe_text(st.session_state.subject)}
    </div>
    """)

    st.divider()

    st.subheader("Study Tools")

    if st.button("Generate Summary", use_container_width=True):

        if message_count == 0:

            st.session_state.summary_notice = (
                "Start a conversation before generating a summary."
            )

        else:

            try:

                with st.spinner("Generating study summary..."):

                    result = bot.summarize_conversation()

                st.session_state.summary_result = result
                st.session_state.summary_notice = None

            except Exception as e:

                st.session_state.summary_notice = (
                    f"Could not generate summary: {e}"
                )

        st.rerun()

    st.divider()

    st.subheader("Study Tip")

    render_html("""
    <div class="study-tip">

        <strong>Learn actively</strong>

        <p style="margin:8px 0 0 0;">
            Try explaining every concept in your own
            words after learning it. This helps improve
            understanding and long-term memory.
        </p>

    </div>
    """)
