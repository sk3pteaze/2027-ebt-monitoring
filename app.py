import streamlit as st

from tabs.tab_1 import tab_1
from tabs.tab_2 import tab_2
from components.refresh_button import render_refresh_button


st.set_page_config(
    page_title="EBT Dashboard 2027",
    page_icon="📊",
    layout="wide"
)


st.title("📊 EBT 2027")
render_refresh_button(
    apps_script_url=st.secrets.get("APPS_SCRIPT_URL")
)


# ==========================================================
# TABS
# ==========================================================

tab1, tab2 = st.tabs([
    "📋 Monitoring Proposal",
    "📊 Progress Matrix"
])


# ==========================================================
# TAB 1
# ==========================================================

with tab1:
    tab_1()


# ==========================================================
# TAB 2
# ==========================================================

with tab2:
    tab_2()