
# 🎼 Cadenza – Intelligence in Harmony

Cadenza is an AI orchestration assistant that **advises** (it never composes for you).  
This repo is ready for GitHub + Streamlit Cloud deployment.

---

## 🚀 Features
- 3 advisory modes: **Safe & Subtle • Balanced & Blended • Bold & Cinematic**
- Text/MusicXML description input
- Branded header with logo + tagline
- API mode (with `OPENAI_API_KEY`) or Mock mode (no key required)

---

## ⚡ Run Locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## 🌐 Deploy to Streamlit Cloud
[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

1) Push this folder to your **GitHub** repo (public).  
2) On **Streamlit Cloud**, create a new app pointing to `streamlit_app.py`.  
3) In **Secrets**, add:
```toml
OPENAI_API_KEY = "your_key_here"
```
4) Deploy — you’ll get a live link like `https://yourname-cadenza.streamlit.app`.

---

## 🪶 Branding
- Replace `/assets/cadenza_logo.png` with your final logo (same filename) to update the header + favicon.
