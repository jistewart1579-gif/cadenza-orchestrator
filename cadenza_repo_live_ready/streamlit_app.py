
import streamlit as st
from PIL import Image
import os

try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

st.set_page_config(page_title="Cadenza", page_icon="assets/cadenza_logo.png", layout="wide")

# Header with logo
logo = Image.open("assets/cadenza_logo.png")
col1, col2 = st.columns([1,4])
with col1:
    st.image(logo, use_column_width=True)
with col2:
    st.markdown("<h1 style='color:gold;margin-bottom:0;'>Cadenza</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='margin-top:4px;'><i>Intelligence in Harmony</i></h3>", unsafe_allow_html=True)

st.divider()

st.caption("Prototype — advisory only. Does not generate full scores.")

# Input controls
text = st.text_area("Describe your passage or paste a short MusicXML excerpt", height=180, placeholder="e.g., Lyrical violin melody in E minor, 8 bars, moderate tempo.")

colA, colB, colC = st.columns(3)
with colA:
    ensemble = st.selectbox("Ensemble", ["String Quartet","Chamber (10–20)","Full Orchestra","Strings + Solo Winds","Hybrid (Electronic + Orchestra)"])
with colB:
    desired = st.selectbox("Desired Sound", ["Warm & Lush","Bright & Heroic","Mysterious & Airy","Tense & Driving","Transparent Chamber"])
with colC:
    depth = st.slider("Detail Level", 1, 5, 3)

api_mode = False
if OPENAI_AVAILABLE and "OPENAI_API_KEY" in st.secrets and st.secrets["OPENAI_API_KEY"]:
    api_mode = True
    st.success("OpenAI key detected — API mode enabled.")
else:
    st.info("No OpenAI key detected — using mock responses. Add OPENAI_API_KEY in Streamlit Secrets to enable API mode.")

def mock_response():
    return f"""**Ensemble:** {ensemble}  
**Desired:** {desired}

**1) Safe & Subtle**
- Double melody with 2nd vlns at unison/8vb in bars 4–8 for warmth.
- Clarinet supports line in middle register; keep brass tacet.
- Light harp arpeggios to fill harmony without masking.

**2) Balanced & Blended**
- Violins + violas in 3rds; bassoons double celli at 8vb for body.
- Horns in 6ths on cadences; contrabass pizz reinforces pulse.
- Shared melody handoff to flutes for color at mm. 9–12.

**3) Bold & Cinematic**
- Melody to horns unison; trumpets octave above on peaks.
- Low brass + timpani reinforce harmonic rhythm; strings trem for lift.
- Winds in parallel 10ths as answering figures.

*Rationale:* Emphasizes clarity of melody while shaping density around climaxes; registers chosen to avoid masking your core line."""

def call_openai(prompt):
    if not api_mode:
        return mock_response()
    try:
        # Backwards-compatible call; edit as needed for your installed openai library
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system","content": "You are Cadenza, a professional orchestration mentor. You advise, you do not compose. Always give three strategies: 1) Safe & Subtle, 2) Balanced & Blended, 3) Bold & Cinematic. Explain the reasoning briefly. Avoid copying specific works."},
                {"role":"user","content": f"Ensemble: {ensemble}\nDesired sound: {desired}\nDetail level: {depth}\nInput: {text}"}
            ],
            max_tokens=600,
            temperature=0.6
        )
        return resp["choices"][0]["message"]["content"]
    except Exception as e:
        return "OpenAI request failed: " + str(e) + "\n\nUsing mock suggestions instead:\n\n" + mock_response()

if st.button("Get Orchestration Advice"):
    with st.spinner("Thinking like an orchestrator…"):
        out = call_openai(text)
    st.markdown("### Suggestions")
    st.markdown(out)

st.markdown("---")
st.caption("© Cadenza — Ethical AI for Music. You own your output. No copyrighted training data.")
