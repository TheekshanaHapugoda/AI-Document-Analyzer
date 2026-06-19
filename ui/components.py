import streamlit as st

def render_header():
    st.title("📄 AI Document Analyzer")
    st.markdown("Extract insights, summaries, and structural requirements from your documents using AI.")
    
def display_result(title: str, content: str):
    with st.expander(f"📌 {title}", expanded=True):
        st.markdown(content)
