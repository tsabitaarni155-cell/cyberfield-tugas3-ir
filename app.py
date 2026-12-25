"""Cyberfield — Streamlit entry point."""
import streamlit as st
from streamlit.components.v1 import declare_component
from ui.service import ROOT, catalog, search

st.set_page_config(page_title="Cyberfield — Pencarian keamanan siber",
                   page_icon=str(ROOT / "assets/ikon_cyberfield.png"), layout="wide")
st.markdown("""<style>
header[data-testid=stHeader]{display:none}
.stMain{overflow-y:auto!important}.stMainBlockContainer{padding:0!important;max-width:none!important}
.stVerticalBlock{gap:0!important}iframe[title*="cyberfield"]{height:100vh!important;height:100dvh!important;width:100%!important;display:block;border:0}
[data-stale=true]{opacity:1!important}.stApp{background:#0b0b0c}</style>""", unsafe_allow_html=True)

studio = declare_component("cyberfield_studio7", path=str(ROOT / "web"))
state = st.session_state
req = studio(data=catalog(), answer=state.get("answer"), key="lab", default=None)
if req and req.get("id") != state.get("answer", {}).get("id"):
    state.answer = search(req)
    st.rerun()
