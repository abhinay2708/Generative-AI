import streamlit as st
from langchain_mistralai import ChatMistralAI
from langchain.messages import AIMessage, SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Mistral AI ChatBot",
    page_icon="🔥",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,300;0,400;1,300&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0a0a0f;
    color: #e8e4d9;
    font-family: 'DM Mono', monospace;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 60% at 50% -10%, rgba(255, 100, 30, 0.12) 0%, transparent 65%),
        #0a0a0f;
}

[data-testid="stHeader"] { background: transparent; }

.block-container {
    max-width: 780px;
    padding: 2rem 1.5rem 6rem;
}

/* ── Title ── */
.chat-header {
    text-align: center;
    padding: 2.5rem 0 2rem;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    margin-bottom: 2rem;
}
.chat-header h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #ff6420 0%, #ff9a5c 50%, #ffe0c8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.1;
}
.chat-header p {
    color: rgba(232, 228, 217, 0.35);
    font-size: 0.72rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-top: 0.5rem;
    font-weight: 300;
}

/* ── Message bubbles ── */
.msg-row {
    display: flex;
    margin-bottom: 1.1rem;
    animation: fadeUp 0.25s ease both;
}
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
.msg-row.user  { justify-content: flex-end; }
.msg-row.bot   { justify-content: flex-start; }

.bubble {
    max-width: 72%;
    padding: 0.75rem 1.1rem;
    border-radius: 4px;
    font-size: 0.875rem;
    line-height: 1.65;
    white-space: pre-wrap;
    word-break: break-word;
}

.bubble.user {
    background: rgba(255, 100, 32, 0.15);
    border: 1px solid rgba(255, 100, 32, 0.35);
    color: #ffd4b8;
    border-radius: 12px 4px 12px 12px;
}

.bubble.bot {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    color: #e8e4d9;
    border-radius: 4px 12px 12px 12px;
}

.label {
    font-size: 0.6rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
    font-weight: 400;
}
.label.user { color: rgba(255, 140, 60, 0.55); text-align: right; }
.label.bot  { color: rgba(255,255,255,0.22); }

.msg-wrap { display: flex; flex-direction: column; max-width: 72%; }
.msg-wrap.user { align-items: flex-end; }
.msg-wrap.bot  { align-items: flex-start; }

/* ── Input bar ── */
[data-testid="stChatInput"] {
    position: fixed;
    bottom: 0;
    left: 50%;
    transform: translateX(-50%);
    width: min(780px, 100vw);
    background: rgba(10, 10, 15, 0.92);
    backdrop-filter: blur(12px);
    border-top: 1px solid rgba(255,255,255,0.07);
    padding: 1rem 1.5rem 1.2rem;
}

[data-testid="stChatInput"] textarea {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 8px !important;
    color: #e8e4d9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.85rem !important;
    caret-color: #ff6420;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: rgba(255, 100, 32, 0.5) !important;
    box-shadow: 0 0 0 3px rgba(255, 100, 32, 0.08) !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] { color: rgba(255, 140, 60, 0.7) !important; }

/* hide streamlit chrome */
#MainMenu, footer, [data-testid="stToolbar"] { display: none !important; }
</style>

<div class="chat-header">
    <h1>Mistral Chat</h1>
    <p>mistral-small-2506 · funny ai agent</p>
</div>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a funny AI Agent")
    ]

if "model" not in st.session_state:
    st.session_state.model = ChatMistralAI(model="mistral-small-2506")

# ── Render history ─────────────────────────────────────────────
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.markdown(f"""
        <div class="msg-row user">
            <div class="msg-wrap user">
                <div class="label user">You</div>
                <div class="bubble user">{msg.content}</div>
            </div>
        </div>""", unsafe_allow_html=True)
    elif isinstance(msg, AIMessage):
        st.markdown(f"""
        <div class="msg-row bot">
            <div class="msg-wrap bot">
                <div class="label bot">Mistral</div>
                <div class="bubble bot">{msg.content}</div>
            </div>
        </div>""", unsafe_allow_html=True)

# ── Input ──────────────────────────────────────────────────────
if prompt := st.chat_input("Say something…"):
    st.session_state.messages.append(HumanMessage(content=prompt))
    st.markdown(f"""
    <div class="msg-row user">
        <div class="msg-wrap user">
            <div class="label user">You</div>
            <div class="bubble user">{prompt}</div>
        </div>
    </div>""", unsafe_allow_html=True)

    with st.spinner(""):
        response = st.session_state.model.invoke(st.session_state.messages)

    st.session_state.messages.append(AIMessage(content=response.content))
    st.markdown(f"""
    <div class="msg-row bot">
        <div class="msg-wrap bot">
            <div class="label bot">Mistral</div>
            <div class="bubble bot">{response.content}</div>
        </div>
    </div>""", unsafe_allow_html=True)