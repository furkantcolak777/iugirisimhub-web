import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="İÜ Girişim Hub · Kampüs Venture Studio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        #MainMenu, header, footer {visibility: hidden;}
        .block-container {padding: 0 !important; max-width: 100% !important;}
        iframe {display: block;}
    </style>
""", unsafe_allow_html=True)

with open("index.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=3400, scrolling=True)
