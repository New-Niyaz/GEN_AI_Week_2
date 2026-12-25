import datetime
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Daily Fact Brew ☕ | Day 10 LangChain App",
    page_icon="☕",
    layout="centered",
)

# --- CUSTOM RETRO POP-ART / DOODLE CSS (MATCHING YOUR IMAGE) ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Space+Mono:wght@400;700&display=swap');

    /* Sky blue main background */
    .stApp {
        background-color: #4A90E2;
        background-image: 
            radial-gradient(rgba(255, 255, 255, 0.25) 1.5px, transparent 1.5px),
            radial-gradient(rgba(15, 61, 117, 0.12) 1.5px, transparent 1.5px);
        background-size: 36px 36px;
        background-position: 0 0, 18px 18px;
        font-family: 'Fredoka', sans-serif;
    }

    /* Hide default Streamlit header/footer clutter */
    header[data-testid="stHeader"] {
        background: transparent;
    }

    /* Floating doodle badges container */
    .doodle-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
        padding: 0 8px;
        font-family: 'Space Mono', monospace;
        font-weight: 700;
    }

    .doodle-pill {
        display: inline-block;
        padding: 6px 14px;
        border: 3px solid #0B2545;
        border-radius: 12px;
        box-shadow: 4px 4px 0px #0B2545;
        color: #0B2545;
        font-size: 0.9rem;
        transform: rotate(-2deg);
    }

    .pill-cream { background: #FFF3B0; transform: rotate(-4deg); }
    .pill-green { background: #2EC4B6; color: #FFFFFF; transform: rotate(2deg); }
    .pill-pink  { background: #F08CAE; transform: rotate(-3deg); }
    .pill-orange { background: #F2542D; color: #FFFFFF; transform: rotate(4deg); }

    /* Hero Title Banner */
    .hero-box {
        background-color: #FFB800;
        border: 4px solid #0B2545;
        border-radius: 20px;
        padding: 20px 24px;
        text-align: center;
        box-shadow: 8px 8px 0px #0B2545;
        margin-bottom: 24px;
    }

    .hero-title {
        font-family: 'Fredoka', sans-serif;
        font-size: 2.3rem;
        font-weight: 700;
        color: #0B2545;
        margin: 0;
        line-height: 1.1;
    }

    .hero-sub {
        font-family: 'Space Mono', monospace;
        font-size: 0.95rem;
        color: #0B2545;
        margin-top: 8px;
        font-weight: 700;
    }

    /* Deep Navy Coffee-Mug Style Control Card */
    .mug-card {
        background-color: #0F3D75;
        border: 4px solid #0B2545;
        border-radius: 18px 18px 32px 32px;
        padding: 20px;
        box-shadow: 8px 8px 0px #0B2545;
        color: #FFFFFF;
        margin-bottom: 20px;
    }

    /* Result Fact Card */
    .fact-card {
        background-color: #FFF8DC;
        border: 4px solid #0B2545;
        border-radius: 20px;
        padding: 24px;
        box-shadow: 8px 8px 0px #0B2545;
        color: #0B2545;
        margin-top: 20px;
        font-family: 'Fredoka', sans-serif;
        font-size: 1.08rem;
        line-height: 1.6;
    }

    .fact-card-header {
        display: inline-block;
        background-color: #F2542D;
        color: #FFFFFF;
        font-family: 'Space Mono', monospace;
        font-weight: 700;
        font-size: 0.85rem;
        padding: 4px 12px;
        border: 3px solid #0B2545;
        border-radius: 999px;
        box-shadow: 3px 3px 0px #0B2545;
        margin-bottom: 12px;
    }

    /* Labels inside dark mug card */
    label, .stRadio label, .stSelectbox label, .stDateInput label {
        color: #FFF8DC !important;
        font-family: 'Fredoka', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }

    /* Retro CTRL Key Button */
    div.stButton > button {
        background-color: #FFF3B0 !important;
        color: #0B2545 !important;
        font-family: 'Space Mono', monospace !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        border: 4px solid #0B2545 !important;
        border-radius: 14px !important;
        padding: 12px 24px !important;
        box-shadow: 6px 6px 0px #0B2545 !important;
        width: 100%;
        transition: all 0.1s ease-in-out;
    }

    div.stButton > button:hover {
        background-color: #FFB800 !important;
        transform: translate(2px, 2px);
        box-shadow: 4px 4px 0px #0B2545 !important;
    }

    div.stButton > button:active {
        transform: translate(5px, 5px);
        box-shadow: 1px 1px 0px #0B2545 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- FLOATING DOODLE HEADER ---
st.markdown(
    """
    <div class="doodle-bar">
        <span class="doodle-pill pill-cream">CTRL + FACT</span>
        <span class="doodle-pill pill-green">&lt;/&gt; LangChain</span>
        <span class="doodle-pill pill-pink">💬 Real-Time</span>
        <span class="doodle-pill pill-orange">✱ Day 10</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- HERO BANNER ---
today = datetime.date.today()
st.markdown(
    f"""
    <div class="hero-box">
        <p class="hero-title">😊☕ Daily Fact Brew</p>
        <p class="hero-sub">Real-time surprising facts for any date • Today is {today.strftime('%B %d, %Y')}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- CONTROLS (MUG CONTAINER) ---
st.markdown('<div class="mug-card">', unsafe_allow_html=True)

col1, col2 = st.columns([1.2, 1])

with col1:
    selected_date = st.date_input(
        "📅 Pick a Date to Brew Facts",
        value=today,
        min_value=datetime.date(1900, 1, 1),
        max_value=datetime.date(2100, 12, 31),
    )

with col2:
    provider = st.selectbox(
        "⚡ Choose AI Engine",
        ["OpenAI (gpt-4o-mini)", "Ollama (qwen2.5 - Local)"],
    )

mood = st.selectbox(
    "🎨 Fact Vibe",
    [
        "Mind-Blowing & Surprising",
        "Science, Tech & Space",
        "Funny & Weird History",
        "Pop Culture, Sports & Gaming",
    ],
)

fact_count = st.slider("✱ How many facts?", min_value=1, max_value=5, value=3)

st.markdown("</div>", unsafe_allow_html=True)

# --- LANGCHAIN PIPELINE ---
def get_llm(selected_provider: str):
    if "OpenAI" in selected_provider:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            st.error("OPENAI_API_KEY not found in .env file. Switch to Ollama or add your key.")
            st.stop()
        return ChatOpenAI(model="gpt-4o-mini", temperature=0.8)
    else:
        return ChatOllama(model="qwen2.5", temperature=0.8)


def build_chain(llm):
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are Daily Fact Brew, a witty and enthusiastic historian. "
                "Always give accurate, real-world surprising facts that happened on the given calendar date (month and day) across history. "
                "Keep each fact punchy, clear, and fun to read. Include the year for each fact. "
                "Format the output cleanly with numbered items and short bold titles.",
            ),
            (
                "human",
                "Give me {count} surprising facts about the date **{month_day}** "
                "(full selected date: {full_date}). "
                "Focus on the vibe: **{vibe}**.",
            ),
        ]
    )
    return prompt | llm | StrOutputParser()


# --- ACTION BUTTON ---
if st.button("👆 BREW SURPRISING FACTS"):
    month_day_str = selected_date.strftime("%B %d")
    full_date_str = selected_date.strftime("%B %d, %Y")

    with st.spinner(f"Brewing {fact_count} surprising facts for {month_day_str}... ☕"):
        try:
            llm = get_llm(provider)
            chain = build_chain(llm)
            result = chain.invoke(
                {
                    "count": fact_count,
                    "month_day": month_day_str,
                    "full_date": full_date_str,
                    "vibe": mood,
                }
            )

            st.markdown(
                f"""
                <div class="fact-card">
                    <div class="fact-card-header">📅 {month_day_str.upper()} • {mood.upper()}</div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(result)
            st.markdown("</div>", unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Oops! Could not brew facts: {e}")