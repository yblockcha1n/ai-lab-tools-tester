import streamlit as st
from src.ui.app import run_app

if __name__ == "__main__":
    st.set_page_config(
        page_title="Head Extraction Tool",
        page_icon="✂️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    run_app()