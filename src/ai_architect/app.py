import os
import requests
import streamlit as st

API_BASE = os.getenv("ARCHITECT_API_URL", "http://localhost:8000")

st.set_page_config(page_title="AI Architect", page_icon="🏗️", layout="centered")

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #0f1117 !important;
    font-family: 'Inter', sans-serif;
    color: #e2e8f0;
}
[data-testid="stHeader"], [data-testid="stToolbar"] { display: none !important; }
[data-testid="stMainBlockContainer"] { max-width: 740px !important; padding: 0 1rem 8rem !important; }

.topbar {
    position: sticky; top: 0; z-index: 100;
    background: #0f1117; border-bottom: 1px solid #1e2433;
    padding: 1rem 0 0.75rem; margin-bottom: 1.5rem;
    display: flex; align-items: center; gap: 0.6rem;
}
.topbar-dot { width: 8px; height: 8px; border-radius: 50%; background: #3b82f6; box-shadow: 0 0 8px #3b82f680; }
.topbar h1 { font-size: 0.9rem; font-weight: 600; color: #e2e8f0; }
.topbar-sub { font-size: 0.7rem; color: #374151; margin-left: auto; font-family: 'JetBrains Mono', monospace; }

.msg-row { display: flex; gap: 0.65rem; margin-bottom: 1.25rem; align-items: flex-start; }
.msg-row.user { flex-direction: row-reverse; }
.avatar { width: 28px; height: 28px; border-radius: 7px; display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 700; flex-shrink: 0; font-family: 'JetBrains Mono', monospace; }
.avatar.ai   { background: #1e2d4a; color: #60a5fa; border: 1px solid #1e3a5f; }
.avatar.user { background: #1e1a2e; color: #a78bfa; border: 1px solid #2e1f5e; }
.bubble { max-width: 85%; padding: 0.75rem 1rem; border-radius: 12px; font-size: 0.875rem; line-height: 1.7; color: #e2e8f0; }
.bubble.ai   { background: #161b27; border: 1px solid #1e2433; border-top-left-radius: 3px; }
.bubble.user { background: #151228; border: 1px solid #251d42; border-top-right-radius: 3px; color: #c4b5fd; }
.bubble p { margin-bottom: 0.5rem; } .bubble p:last-child { margin-bottom: 0; }
.bubble ul, .bubble ol { padding-left: 1.3rem; margin: 0.3rem 0; }
.bubble li { margin-bottom: 0.25rem; }
.bubble strong { color: #f1f5f9; font-weight: 600; }
.bubble em { color: #94a3b8; }
.bubble code { font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; background: #0d1117; border: 1px solid #1e2433; border-radius: 4px; padding: 0.1rem 0.35rem; color: #7dd3fc; }
.bubble pre { background: #0d1117; border: 1px solid #1e2433; border-radius: 8px; padding: 0.8rem 1rem; overflow-x: auto; margin: 0.5rem 0; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; color: #94a3b8; line-height: 1.6; }
.bubble h1 { font-size: 1.05rem; font-weight: 600; color: #f1f5f9; margin: 0.8rem 0 0.35rem; }
.bubble h2 { font-size: 0.95rem; font-weight: 600; color: #f1f5f9; margin: 0.7rem 0 0.3rem; }
.bubble h3 { font-size: 0.875rem; font-weight: 600; color: #cbd5e1; margin: 0.6rem 0 0.25rem; }
.bubble hr { border: none; border-top: 1px solid #1e2433; margin: 0.6rem 0; }
.bubble blockquote { border-left: 2px solid #1e3a5f; padding-left: 0.75rem; color: #64748b; margin: 0.4rem 0; font-style: italic; }

.typing { display: flex; align-items: center; gap: 4px; padding: 0.25rem 0; }
.typing span { width: 5px; height: 5px; border-radius: 50%; background: #3b82f6; opacity: 0.4; animation: tdot 1.2s ease-in-out infinite; }
.typing span:nth-child(2) { animation-delay: 0.2s; } .typing span:nth-child(3) { animation-delay: 0.4s; }
@keyframes tdot { 0%,80%,100%{transform:translateY(0);opacity:.4} 40%{transform:translateY(-4px);opacity:1} }

/* Streamlit overrides */
div[data-testid="stTextInput"] > label { display: none !important; }
div[data-testid="stTextInput"] > div > div > input {
    background: #161b27 !important; border: 1px solid #1e2433 !important;
    border-radius: 10px !important; color: #e2e8f0 !important;
    font-family: 'Inter', sans-serif !important; font-size: 0.875rem !important;
    padding: 0.65rem 0.9rem !important;
}
div[data-testid="stTextInput"] > div > div > input:focus { border-color: #3b82f6 !important; box-shadow: 0 0 0 2px rgba(59,130,246,0.12) !important; }
div[data-testid="stTextInput"] > div > div > input::placeholder { color: #374151 !important; }

div[data-testid="stButton"] > button {
    background: #161b27 !important; border: 1px solid #1e2433 !important;
    color: #94a3b8 !important; border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important; font-size: 0.8rem !important;
    font-weight: 500 !important; padding: 0.35rem 0.85rem !important; transition: all 0.15s !important;
}
div[data-testid="stButton"] > button:hover { border-color: #3b82f6 !important; color: #60a5fa !important; background: rgba(59,130,246,0.07) !important; }
div[data-testid="stButton"] > button[kind="primary"] { background: #1d4ed8 !important; border-color: #1d4ed8 !important; color: #fff !important; }
div[data-testid="stHorizontalBlock"] { gap: 0.4rem !important; }
div[data-testid="stDownloadButton"] > button { background: #161b27 !important; border: 1px solid #1e2433 !important; color: #94a3b8 !important; border-radius: 8px !important; font-size: 0.8rem !important; }
div[data-testid="stSpinner"] p { color: #4b5563 !important; font-size: 0.8rem !important; font-family: 'JetBrains Mono', monospace !important; }
</style>
""", unsafe_allow_html=True)


# Markdown renderer
def md(text: str) -> str:
    import re
    lines = text.split("\n")
    out, in_code, in_ul, in_ol = [], False, False, False

    def inline(t):
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
        t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
        t = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2" style="color:#60a5fa">\1</a>', t)
        return t

    for line in lines:
        if line.strip().startswith("```"):
            if not in_code:
                if in_ul: out.append("</ul>"); in_ul = False
                if in_ol: out.append("</ol>"); in_ol = False
                out.append("<pre>"); in_code = True
            else:
                out.append("</pre>"); in_code = False
            continue
        if in_code:
            out.append(line.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"))
            continue

        s = line.strip()
        is_li = s.startswith("- ") or s.startswith("* ")
        is_ol = bool(__import__("re").match(r"^\d+\.\s", s))
        if in_ul and not is_li: out.append("</ul>"); in_ul = False
        if in_ol and not is_ol: out.append("</ol>"); in_ol = False

        if   s.startswith("#### "): out.append(f"<h3>{inline(s[5:])}</h3>")
        elif s.startswith("### "):  out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("## "):   out.append(f"<h2>{inline(s[3:])}</h2>")
        elif s.startswith("# "):    out.append(f"<h1>{inline(s[2:])}</h1>")
        elif s.startswith("> "):    out.append(f"<blockquote>{inline(s[2:])}</blockquote>")
        elif s in ("---", "***", "___"): out.append("<hr>")
        elif is_li:
            if not in_ul: out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline(s[2:])}</li>")
        elif is_ol:
            if not in_ol: out.append("<ol>"); in_ol = True
            out.append(f"<li>{inline(__import__('re').sub(r'^\\d+\\.\\s','',s))}</li>")
        elif s == "": out.append("")
        else: out.append(f"<p>{inline(s)}</p>")

    if in_ul: out.append("</ul>")
    if in_ol: out.append("</ol>")
    if in_code: out.append("</pre>")
    return "\n".join(out)


# Render Helpers

def bubble(role: str, content: str):
    avatar = "AI" if role == "ai" else "ME"
    body = md(content) if role == "ai" else f"<p>{content}</p>"
    st.markdown(f"""
    <div class="msg-row {role}">
        <div class="avatar {role}">{avatar}</div>
        <div class="bubble {role}">{body}</div>
    </div>""", unsafe_allow_html=True)


def typing_bubble():
    st.markdown("""
    <div class="msg-row ai"><div class="avatar ai">AI</div>
    <div class="bubble ai"><div class="typing"><span></span><span></span><span></span></div></div></div>
    """, unsafe_allow_html=True)


# API calls

def api_clarify(product_idea: str) -> dict:
    resp = requests.post(f"{API_BASE}/clarify", json={"product_idea": product_idea}, timeout=120)
    resp.raise_for_status()
    return resp.json()


def api_generate(product_idea: str, questions: list, answers: dict) -> dict:
    payload = {
        "product_idea": product_idea,
        "questions": questions,
        "answers": answers,
    }
    resp = requests.post(f"{API_BASE}/generate", json=payload, timeout=300)
    resp.raise_for_status()
    return resp.json()


# Session state
def init():
    defaults = {
        "messages":   [],      # [{role, content}]
        "stage":      "idle",  # idle | clarifying | building | done
        "product_idea": "",
        "questions":  [],
        "q_idx":      0,
        "answers":    {},
        "arch_output": "",
        "req_output":  "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init()


# Top bar
col_t, col_b = st.columns([5, 1])
with col_t:
    st.markdown("""
    <div class="topbar">
        <div class="topbar-dot"></div>
        <h1>AI Architect</h1>
        <span class="topbar-sub">crewai · modal</span>
    </div>""", unsafe_allow_html=True)
with col_b:
    st.markdown("<div style='padding-top:0.9rem'></div>", unsafe_allow_html=True)
    if st.session_state.stage != "idle":
        if st.button("New chat"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()


# Render existing history
for msg in st.session_state.messages:
    bubble(msg["role"], msg["content"])


# IDLE — take product idea input
if st.session_state.stage == "idle":
    if not st.session_state.messages:
        st.markdown("""
        <div class="msg-row ai"><div class="avatar ai">AI</div>
        <div class="bubble ai">
            <p>Hey! Describe your product idea and I'll design the backend architecture.</p>
            <p style="color:#374151;font-size:0.8rem;margin-top:0.3rem">
                I'll ask a few clarifying questions if needed, then generate a full blueprint.
            </p>
        </div></div>""", unsafe_allow_html=True)

    idea = st.chat_input("Describe your product idea...")
    if idea and idea.strip():
        st.session_state.product_idea = idea.strip()
        st.session_state.messages.append({"role": "user", "content": idea.strip()})
        st.session_state.stage = "clarifying"
        st.rerun()


# CLARIFYING — call /clarify, then ask questions one by one
elif st.session_state.stage == "clarifying":

    # First run: hit the API
    if not st.session_state.questions and "_clarified" not in st.session_state:
        typing_ph = st.empty()
        typing_ph.markdown("""
        <div class="msg-row ai"><div class="avatar ai">AI</div>
        <div class="bubble ai"><div class="typing"><span></span><span></span><span></span></div></div></div>
        """, unsafe_allow_html=True)

        with st.spinner("Running clarifier..."):
            try:
                result = api_clarify(st.session_state.product_idea)
            except Exception as e:
                typing_ph.empty()
                st.error(f"Clarifier API error: {e}")
                st.stop()

        typing_ph.empty()
        st.session_state["_clarified"] = True

        if result["needs_clarification"] and result["questions"]:
            st.session_state.questions = result["questions"]
            st.session_state.q_idx = 0
            n = len(result["questions"])
            intro = f"Before I design the architecture, I have {n} quick question{'s' if n > 1 else ''}:"
            st.session_state.messages.append({"role": "ai", "content": intro})
        else:
            # No clarification needed — go straight to building
            st.session_state.messages.append({"role": "ai", "content": "Got it — no clarification needed. Generating your architecture now..."})
            st.session_state.stage = "building"

        st.rerun()

    # Ask questions one by one
    questions = st.session_state.questions
    idx = st.session_state.q_idx

    if idx >= len(questions):
        # Done with Q&A
        st.session_state.messages.append({"role": "ai", "content": "Got it — generating your architecture now..."})
        st.session_state.stage = "building"
        st.rerun()

    q = questions[idx]

    # Show the current question as a bubble
    q_text = f"**{q['label']}**\n\n{q['question']}"
    if q.get("hint"):
        q_text += f"\n\n*{q['hint']}*"
    bubble("ai", q_text)

    # Option buttons
    selected = None
    options = q.get("options", [])
    if options:
        cols = st.columns(min(len(options), 4))
        for i, opt in enumerate(options):
            with cols[i % len(cols)]:
                if st.button(opt, key=f"opt_{idx}_{i}"):
                    selected = opt

    if selected:
        st.session_state.answers[q["id"]] = selected
        st.session_state.messages.append({"role": "user", "content": selected})
        st.session_state.messages.append({"role": "ai", "content": "Got it."})
        st.session_state.q_idx += 1
        st.rerun()
    else:
        custom = st.chat_input("Type your answer...", key=f"chat_{idx}")
        if custom and custom.strip():
            st.session_state.answers[q["id"]] = custom.strip()
            st.session_state.messages.append({"role": "user", "content": custom.strip()})
            st.session_state.messages.append({"role": "ai", "content": "Got it."})
            st.session_state.q_idx += 1
            st.rerun()


# BUILDING — call /generate, show spinner, render result
elif st.session_state.stage == "building":
    with st.spinner("Running agents — this may take a minute..."):
        try:
            result = api_generate(
                st.session_state.product_idea,
                st.session_state.questions,
                st.session_state.answers,
            )
        except Exception as e:
            st.error(f"Generate API error: {e}")
            st.stop()

    st.session_state.req_output  = result.get("requirements", "")
    st.session_state.arch_output = result.get("architecture", "")

    st.session_state.messages.append({
        "role": "ai",
        "content": st.session_state.req_output,
    })

    st.session_state.messages.append({
        "role": "ai",
        "content": st.session_state.arch_output,
    })
    st.session_state.stage = "done"
    st.rerun()


# DONE — download options
elif st.session_state.stage == "done":
    cols = st.columns(3)
    with cols[0]:
        st.download_button(
            "⬇ Architecture",
            data=st.session_state.arch_output,
            file_name="architecture.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with cols[1]:
        if st.session_state.req_output:
            st.download_button(
                "⬇ Requirements",
                data=st.session_state.req_output,
                file_name="requirements.md",
                mime="text/markdown",
                use_container_width=True,
            )
    with cols[2]:
        if st.button("+ New chat", use_container_width=True):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()