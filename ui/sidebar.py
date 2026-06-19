import streamlit as st

def render_sidebar():
    st.sidebar.title("Configuration")
    
    analysis_mode = st.sidebar.radio(
        "Select Analysis Mode",
        ["General Document", "Business Document"]
    )
    
    selected_features = []
    
    if analysis_mode == "General Document":
        st.sidebar.subheader("General Features")
        if st.sidebar.checkbox("Document Summary", value=True):
            selected_features.append("general_summary")
        if st.sidebar.checkbox("Key Points Extraction"):
            selected_features.append("general_key_points")
        if st.sidebar.checkbox("Glossary Generation"):
            selected_features.append("general_glossary")
        if st.sidebar.checkbox("Question Generation"):
            selected_features.append("general_questions")
        if st.sidebar.checkbox("Simplified Explanation"):
            selected_features.append("general_explanation")
            
    elif analysis_mode == "Business Document":
        st.sidebar.subheader("Business Features")
        if st.sidebar.checkbox("Business Summary", value=True):
            selected_features.append("business_summary")
        if st.sidebar.checkbox("Functional Requirements"):
            selected_features.append("business_functional_reqs")
        if st.sidebar.checkbox("Non-functional Requirements"):
            selected_features.append("business_non_functional_reqs")
        if st.sidebar.checkbox("User Stories"):
            selected_features.append("business_user_stories")
        if st.sidebar.checkbox("Acceptance Criteria"):
            selected_features.append("business_acceptance_criteria")
        if st.sidebar.checkbox("Risk Identification"):
            selected_features.append("business_risks")
        if st.sidebar.checkbox("Business Glossary"):
            selected_features.append("business_glossary")
            
    return analysis_mode, selected_features
