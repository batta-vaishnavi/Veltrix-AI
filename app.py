
import streamlit as st
from agent import agent


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Veltrix AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "request_text": "",
    "pending_prompt": "",
    "chat_history": [],
    "request_error": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CALLBACKS
# ==========================================

def set_request(prompt):
    st.session_state.request_text = prompt
    st.session_state.request_error = False


def submit_user_request():
    prompt = st.session_state.request_text.strip()

    if prompt:
        st.session_state.pending_prompt = prompt
        st.session_state.request_text = ""
        st.session_state.request_error = False
    else:
        st.session_state.request_error = True


def start_new_chat():
    st.session_state.chat_history = []
    st.session_state.pending_prompt = ""
    st.session_state.request_text = ""
    st.session_state.request_error = False


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def extract_text(content):

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    parts.append(block.get("text", ""))
            elif isinstance(block, str):
                parts.append(block)

        return "\n".join(parts)

    return str(content)


def execute_agent(user_request):

    activity = []

    try:

        with st.spinner("Veltrix AI is thinking..."):

            response = agent.invoke({
                "messages": [
                    {
                        "role": "user",
                        "content": user_request
                    }
                ]
            })

        messages = response["messages"]

        for message in messages:

            if message.type == "ai" and message.tool_calls:

                for call in message.tool_calls:
                    activity.append({
                        "type": "call",
                        "name": call["name"],
                        "input": call["args"]
                    })

            elif message.type == "tool":

                activity.append({
                    "type": "result",
                    "name": message.name,
                    "content": str(message.content)
                })

        final_answer = extract_text(messages[-1].content)

        st.session_state.chat_history.append({
            "question": user_request,
            "answer": final_answer,
            "activity": activity,
            "error": False
        })

    except Exception as error:

        st.session_state.chat_history.append({
            "question": user_request,
            "answer": f"Something went wrong:\n\n{error}",
            "activity": activity,
            "error": True
        })


# ==========================================
# QUICK ACTIONS
# ==========================================

def render_quick_actions(key_prefix):

    st.markdown(
        '<div class="section-heading">QUICK ACTIONS</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.button(
            "⌘  Generate Code\n\nWrite and execute Python programs",
            use_container_width=True,
            key=f"{key_prefix}_generate",
            on_click=set_request,
            args=(
                "Generate a Python program to solve a useful real-world problem.",
            )
        )

    with col2:

        st.button(
            "◎  Search the Web\n\nFind the latest information and news",
            use_container_width=True,
            key=f"{key_prefix}_search",
            on_click=set_request,
            args=(
                "Search the web for the latest developments in artificial intelligence.",
            )
        )

    col3, col4 = st.columns(2)

    with col3:

        st.button(
            "⌗  Calculate\n\nSolve mathematical problems",
            use_container_width=True,
            key=f"{key_prefix}_calculate",
            on_click=set_request,
            args=("Calculate 2387 multiplied by 46.",)
        )

    with col4:

        st.button(
            "⌘  Analyze with Python\n\nRun code and analyze data",
            use_container_width=True,
            key=f"{key_prefix}_python",
            on_click=set_request,
            args=(
                "Use Python to generate the first 10 Fibonacci numbers and calculate their sum.",
            )
        )


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(
            circle at 50% 12%,
            rgba(105, 55, 210, 0.14),
            transparent 40%
        ),
        #080B18 !important;
    color: #F4F2FF;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0D1123;
    border-right: 1px solid rgba(144, 115, 255, 0.15);
}

section[data-testid="stSidebar"] * {
    color: #E5E1FF;
}

.sidebar-brand {
    font-size: 22px;
    font-weight: 750;
    letter-spacing: -0.5px;
    margin: 10px 0 4px 0;
}

.sidebar-subtitle {
    color: #8F91B2;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 25px;
}

.sidebar-section {
    color: #8985AA;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* HEADER */

.brand-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 15px;
}

.brand-icon {
    width: 38px;
    height: 38px;
    border-radius: 12px;
    display: flex;
    justify-content: center;
    align-items: center;
    background: linear-gradient(135deg, #7545D5, #4269E9);
    box-shadow: 0 0 20px rgba(126, 83, 232, 0.3);
    color: white;
    font-size: 22px;
}

.brand-name {
    font-size: 20px;
    font-weight: 750;
    color: white;
}

.online-status {
    color: #72DCA9;
    font-size: 11px;
    margin-left: auto;
}

/* WELCOME */

.welcome-container {
    text-align: center;
    padding-top: 28px;
    padding-bottom: 10px;
}

.orb-container {
    display: flex;
    justify-content: center;
    margin: 30px 0;
}

.orb {
    width: 112px;
    height: 112px;
    flex-shrink: 0;
    border-radius: 50%;
    background: radial-gradient(
        circle at 35% 30%,
        #E4D4FF,
        #B47AFF 28%,
        #7439DC 60%,
        #211052 100%
    );
    box-shadow:
        0 0 25px #8B5CF6,
        0 0 60px rgba(139, 92, 246, 0.55),
        0 0 100px rgba(70, 110, 255, 0.2);
    animation: float 4s ease-in-out infinite;
}

@keyframes float {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-12px);
    }
}

.tagline {
    color: #9B8AE0;
    font-size: 11px;
    letter-spacing: 5px;
    margin-bottom: 18px;
}

.welcome-title {
    color: white;
    font-size: clamp(28px, 4vw, 43px);
    font-weight: 750;
    letter-spacing: -1.5px;
    margin-bottom: 14px;
    line-height: 1.35;
}

.gradient-text {
    background: linear-gradient(
        90deg,
        #B794FF,
        #728CFF,
        #52C8FF
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #A5A8C5;
    font-size: 15px;
    line-height: 1.9;
    margin: 0 auto 25px auto;
    max-width: 600px;
}

/* INPUT */

.stTextArea textarea {
    background: #151A31 !important;
    color: white !important;
    border: 1px solid #55418D !important;
    border-radius: 15px !important;
    padding: 16px !important;
    font-size: 14px !important;
}

.stTextArea textarea:focus {
    border-color: #A47AFF !important;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.2);
}

/* BUTTONS */

.stButton > button {
    background: #171D35 !important;
    color: #E5E1FF !important;
    border: 1px solid rgba(144, 115, 255, 0.28) !important;
    border-radius: 12px !important;
    min-height: 48px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #252044 !important;
    border-color: #A47AFF !important;
    color: white !important;
}

.stButton > button:focus {
    box-shadow: 0 0 0 2px rgba(164, 122, 255, 0.3) !important;
}

.stButton > button p {
    white-space: pre-wrap;
}

/* SECTION HEADINGS */

.section-heading {
    color: #A9A5CC;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-top: 30px;
    margin-bottom: 15px;
}

/* CHAT */

.chat-heading {
    color: white;
    font-size: 25px;
    font-weight: 700;
    margin: 18px 0 25px 0;
}

.user-label {
    color: #B99BFF;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 6px;
}

.assistant-label {
    color: #83B8FF;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 6px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #11172C !important;
    border-color: rgba(144, 115, 255, 0.22) !important;
    border-radius: 15px;
}

div[data-testid="stExpander"] {
    background: #11172C !important;
    border: 1px solid rgba(144, 115, 255, 0.22);
    border-radius: 12px;
}

.streamlit-expanderHeader {
    color: #C4B4FF !important;
    background: #11172C !important;
}

/* FOOTER */

.bottom-note {
    text-align: center;
    color: #686D91;
    font-size: 11px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-brand">✦ Veltrix AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">THINK. CONNECT. EXECUTE.</div>',
        unsafe_allow_html=True
    )

    st.button(
        "＋  New Chat",
        use_container_width=True,
        on_click=start_new_chat,
        key="new_chat"
    )

    st.markdown(
        '<div class="sidebar-section">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.caption("Powered by LangChain and Gemini")

    st.markdown(
        '<div class="sidebar-section">RECENT CONVERSATIONS</div>',
        unsafe_allow_html=True
    )

    if st.session_state.chat_history:

        for chat in reversed(st.session_state.chat_history):

            question = chat["question"].replace("\n", " ")

            if len(question) > 27:
                question = question[:27] + "..."

            st.caption(f"✦ {question}")

    else:
        st.caption("Your conversations will appear here.")

    st.divider()
    st.caption("Veltrix AI · Version 1.0")


# ==========================================
# PROCESS PENDING REQUEST
# ==========================================

if st.session_state.pending_prompt:

    user_request = st.session_state.pending_prompt
    st.session_state.pending_prompt = ""

    execute_agent(user_request)


# ==========================================
# TOP HEADER
# ==========================================

st.markdown("""
<div class="brand-header">
    <div class="brand-icon">✦</div>
    <div class="brand-name">Veltrix AI</div>
    <div class="online-status">● ONLINE</div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.chat_history:

    welcome_html = """
<div class="welcome-container">

    <div class="orb-container">
        <div class="orb"></div>
    </div>

    <div class="tagline">
        THINK. CONNECT. EXECUTE.
    </div>

    <div class="welcome-title">
        Welcome to <span class="gradient-text">Veltrix AI</span>
    </div>

    <div class="subtitle">
        Your intelligent AI assistant.<br>
        What would you like to do today?
    </div>

</div>
"""

    st.html(welcome_html)

    st.markdown(
        '<div class="section-heading">✦ YOUR REQUEST</div>',
        unsafe_allow_html=True
    )

    st.text_area(
        "Your request",
        key="request_text",
        placeholder="Ask Veltrix AI to build, calculate, search, or analyze something...",
        height=105,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([3, 1])

    with col2:

        st.button(
            "Send request  →",
            use_container_width=True,
            key="welcome_send",
            on_click=submit_user_request
        )

    if st.session_state.request_error:
        st.warning("Please enter a request first.")

    render_quick_actions("welcome")


# ==========================================
# CONVERSATION WORKSPACE
# ==========================================

else:

    st.markdown(
        '<div class="chat-heading">Research Conversation</div>',
        unsafe_allow_html=True
    )

    for index, chat in enumerate(st.session_state.chat_history):

        st.markdown(
            '<div class="user-label">YOU</div>',
            unsafe_allow_html=True
        )

        st.markdown(chat["question"])

        st.markdown(
            '<div class="assistant-label">✦ VELTRIX AI</div>',
            unsafe_allow_html=True
        )

        with st.container(border=True):

            if chat.get("error"):
                st.error(chat["answer"])
            else:
                st.markdown(chat["answer"])

        with st.expander(
            f"⚡ Agent Activity — Request {index + 1}",
            expanded=False
        ):

            if not chat["activity"]:
                st.caption("No tools were required for this request.")

            for item in chat["activity"]:

                if item["type"] == "call":

                    st.markdown(
                        f"**Tool Selected:** `{item['name']}`"
                    )

                    st.write("Tool Input:")
                    st.json(item["input"])

                elif item["type"] == "result":

                    st.markdown(
                        f"**Tool Result:** `{item['name']}`"
                    )

                    st.code(item["content"])

        st.markdown("")

    st.divider()

    # CONVERSATION INPUT

    st.markdown(
        '<div class="section-heading">CONTINUE YOUR CONVERSATION</div>',
        unsafe_allow_html=True
    )

    st.text_area(
        "Message",
        key="request_text",
        placeholder="Ask Veltrix AI anything...",
        height=85,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([4, 1])

    with col2:

        st.button(
            "Send  →",
            use_container_width=True,
            key="chat_send",
            on_click=submit_user_request
        )

    if st.session_state.request_error:
        st.warning("Please enter a message first.")

    # QUICK ACTIONS ALSO VISIBLE AFTER RESPONSES

    st.divider()

    render_quick_actions("conversation")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="bottom-note">
    Powered by LangChain and Google Gemini
    <br><br>
    Veltrix AI · Think. Connect. Execute.
</div>
""", unsafe_allow_html=True)
