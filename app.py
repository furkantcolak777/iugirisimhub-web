from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="İÜ Girişim Hub", layout="wide", initial_sidebar_state="collapsed")

html = Path("index.html").read_text(encoding="utf-8")
components.html(html, height=1000, scrolling=True)
