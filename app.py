import streamlit as st
from ai_brain import ask_ai

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(page_title="Aviora", page_icon="∞", layout="wide")

# ---------------- DESIGN ----------------

st.markdown(
    """
<style>

.stApp {
    background: #F7F2E9;
    color: #282A24;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

h1, h2, h3, p, label {
    color: #282A24 !important;
}

[data-testid="stSidebar"] {
    background: #EEE9DF;
    border-right: 1px solid #E0D9CC;
}

.logo {
    text-align: center;
    font-family: Georgia, serif;
    color: #10274B;
}

.hero {
    background: linear-gradient(115deg, #E7E1D4, #D9DFD0);
    border-radius: 22px;
    padding: 42px;
    margin: 25px 0;
    border: 1px solid #D9D5C9;
}

.hero h1 {
    font-family: Georgia, serif;
    font-size: 42px;
    color: #30392A !important;
}

.hero p {
    font-size: 17px;
    color: #50564A !important;
}

.feature-card {
    background: #FFFCF7;
    border: 1px solid #E9E2D7;
    border-radius: 18px;
    padding: 22px 12px;
    text-align: center;
    min-height: 125px;
    box-shadow: 0 4px 14px rgba(55, 60, 45, 0.05);
}

.feature-card h3 {
    font-size: 18px;
    color: #34452F !important;
}

.feature-card p {
    font-size: 13px;
    color: #77776E !important;
}

.stButton button {
    background: #FFFCF7;
    color: #34452F;
    border: 1px solid #E3DDD1;
    border-radius: 13px;
    min-height: 42px;
}

.stButton button:hover {
    background: #E4E9DD;
    color: #34452F;
    border-color: #829273;
}

[data-testid="stTextInput"] input {
    background: #FFFCF7;
    color: #282A24;
    border: 1px solid #DED8CC;
    border-radius: 15px;
    padding: 13px;
}

[data-testid="stChatInput"] {
    background: #FFFCF7;
    border: 1px solid #E3DDD1;
    border-radius: 18px;
}

[data-testid="stChatMessage"] {
    background: #FFFCF7;
    border: 1px solid #E9E2D7;
    border-radius: 17px;
    padding: 15px;
}

[data-testid="stHeader"] {
    background: #F7F2E9;
}

hr {
    border-color: #E1DBCF;
}

</style>
""",
    unsafe_allow_html=True,
)


# ---------------- AVIORA BRAND LOGO ----------------

AVIORA_LOGO = """
<div style="text-align:center; padding:20px 0 28px;">

<svg width="105" height="75" viewBox="0 0 160 110"
     xmlns="http://www.w3.org/2000/svg">

<defs>
  <linearGradient id="avio" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#071B43"/>
    <stop offset="48%" stop-color="#1769B0"/>
    <stop offset="100%" stop-color="#75C6E8"/>
  </linearGradient>
</defs>

<path d="M15 62
         C15 25 49 23 80 58
         C111 93 145 88 145 55
         C145 22 111 23 80 58
         C49 93 15 98 15 62"
      fill="none"
      stroke="url(#avio)"
      stroke-width="13"
      stroke-linecap="round"/>

<path d="M104 19 Q125 2 145 12"
      fill="none"
      stroke="#318BC7"
      stroke-width="3"
      stroke-linecap="round"/>

<circle cx="149" cy="10" r="6" fill="#318BC7"/>

</svg>

<div style="
font-family:Georgia,serif;
font-size:39px;
color:#10274B;
letter-spacing:1px;
margin-top:2px;">
Aviora
</div>

<div style="
font-size:12px;
letter-spacing:3px;
color:#58677A;
margin-top:5px;">
THINK BEYOND LIMITS.
</div>

</div>
"""


# ---------------- CHAT STORAGE ----------------

if "chats" not in st.session_state:
    st.session_state.chats = {}

if "active_chat" not in st.session_state:
    st.session_state.active_chat = None

if "chat_counter" not in st.session_state:
    st.session_state.chat_counter = 0


# ---------------- AI CHAT FUNCTION ----------------


def start_chat(question):

    st.session_state.chat_counter += 1
    chat_id = st.session_state.chat_counter

    st.session_state.chats[chat_id] = {
        "title": question[:35],
        "messages": [{"role": "user", "content": question}],
    }

    st.session_state.active_chat = chat_id

    try:
        answer = ask_ai(question)

    except Exception as e:
        answer = f"Sorry, something went wrong: {e}"

    st.session_state.chats[chat_id]["messages"].append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()


# ---------------- SIDEBAR ----------------

if st.session_state.active_chat is not None:
    with st.sidebar:
        st.markdown(AVIORA_LOGO, unsafe_allow_html=True)

        if st.button("＋ New Chat", use_container_width=True):
            st.session_state.active_chat = None
            st.rerun()

        st.divider()

        st.markdown("### Chat History")

        for chat_id, chat in reversed(list(st.session_state.chats.items())):
            if st.button(
                "💬 " + chat["title"],
                key=f"history_{chat_id}",
                use_container_width=True,
            ):
                st.session_state.active_chat = chat_id
                st.rerun()

        st.divider()

        st.caption("My Documents")
        st.caption("Research")
        st.caption("Settings")


# ---------------- HOME PAGE ----------------

if st.session_state.active_chat is None:
    st.markdown(AVIORA_LOGO, unsafe_allow_html=True)

    st.markdown(
        """
    <div class="hero">
        <h1>Think beyond limits.</h1>
        <p>Your AI Study & Research Agent</p>
        <p>Learn, explore and discover something new every day.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    # Main question search

    with st.form("welcome_question"):
        question = st.text_input(
            "Search Aviora", placeholder="Search for study, research or ask anything..."
        )

        submitted = st.form_submit_button("Explore →")

    if submitted and question.strip():
        start_chat(question.strip())

    # Explore section

    st.markdown("## Explore")

    columns = st.columns(4)

    features = [
        ("🎓", "Study", "Learn concepts"),
        ("📖", "Research", "Explore knowledge"),
        ("📊", "Analysis", "Understand information"),
        ("📝", "Notes", "Create study notes"),
    ]

    for col, feature in zip(columns, features):
        with col:
            st.markdown(
                f"""
            <div class="feature-card">
                <h3>{feature[0]} {feature[1]}</h3>
                <p>{feature[2]}</p>
            </div>
            """,
                unsafe_allow_html=True,
            )

    # Quick Actions

    st.markdown("## Quick Actions")

    columns = st.columns(4)

    actions = [
        ("Ask Question", "Ask me anything about"),
        ("Summarize PDF", "Summarize my PDF about"),
        ("Search Web", "Research information about"),
        ("Generate Notes", "Create study notes about"),
    ]

    for col, (label, prompt) in zip(columns, actions):
        with col:
            if st.button(label, use_container_width=True):
                st.session_state.quick_prompt = prompt
                st.rerun()

    # Quick action topic input

    if "quick_prompt" in st.session_state:
        with st.form("quick_action_form"):
            topic = st.text_input("Enter your topic", placeholder="Type your topic...")

            go = st.form_submit_button("Continue")

        if go and topic.strip():
            question = st.session_state.quick_prompt + " " + topic.strip()

            del st.session_state.quick_prompt

            start_chat(question)

    # Recent Chats

    st.markdown("## Recent Chats")

    if st.session_state.chats:
        for chat_id, chat in reversed(list(st.session_state.chats.items())):
            if st.button(
                "💬 " + chat["title"], key=f"recent_{chat_id}", use_container_width=True
            ):
                st.session_state.active_chat = chat_id
                st.rerun()

    else:
        st.caption("Your recent conversations will appear here.")


# ---------------- CHAT PAGE ----------------

else:
    chat = st.session_state.chats[st.session_state.active_chat]

    st.markdown(AVIORA_LOGO, unsafe_allow_html=True)

    st.caption("Your AI Study & Research Assistant")

    st.divider()

    # Display conversation

    for message in chat["messages"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input

    question = st.chat_input("Ask Aviora anything...")

    if question and question.strip():
        chat["messages"].append({"role": "user", "content": question})

        conversation = "\n".join(
            f"{m['role']}: {m['content']}" for m in chat["messages"]
        )

        with st.spinner("Aviora is thinking..."):
            try:
                answer = ask_ai(conversation)

            except Exception as e:
                answer = f"Sorry, something went wrong: {e}"

        chat["messages"].append({"role": "assistant", "content": answer})

        st.rerun()
