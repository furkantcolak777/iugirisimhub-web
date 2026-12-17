from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="İÜ Girişim Hub · Kampüs Venture Studio",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit'in kendi öğelerini gizleyip siteyi tam ekran yapıyoruz
st.markdown(
    """
    <style>
        #MainMenu, header, footer {visibility: hidden;}
        .stApp {overflow: hidden;}
        .block-container {padding: 0 !important; max-width: 100% !important;}
        iframe {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw !important;
            height: 100vh !important;
            height: 100dvh !important;
            border: none;
            z-index: 999999;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Site kodu ayrı dosyada duruyor: app.py ile aynı klasördeki index.html
html_code = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")

# Sayfa içi bağlantılar (#vizyon, #top) iframe içinde doğru çalışsın
html_code = html_code.replace("<head>", '<head><base href="about:srcdoc">', 1)

st.iframe(html_code, height=800)
