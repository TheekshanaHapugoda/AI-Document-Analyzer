import streamlit as st
from modules.history_manager import HistoryManager

def render_sidebar():
    st.sidebar.markdown("""
        <div style='text-align: center; margin-bottom: 20px;'>
            <h2 style='color: #10B981; font-weight: 800;'>⚙️ Settings</h2>
        </div>
    """, unsafe_allow_html=True)
    
    # Model Selection dropdown
    st.sidebar.markdown("**🤖 AI Model Selection**")
    selected_model = st.sidebar.selectbox(
        "Choose your LLM:",
        options=[
            "gemini-2.5-flash",
            "gemini-2.5-pro",
            "gemini-2.0-flash",
            "gemini-3.5-flash"
        ],
        index=0,
        help="Select which Gemini model to use. If a model is experiencing high demand (503), try switching to another model like gemini-2.0-flash.",
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    
    st.sidebar.markdown("**📑 Document Type**")
    analysis_mode = st.sidebar.radio(
        "Select Document Type",
        ["General Document", "Business Document"],
        key="analysis_mode_radio",
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    
    selected_features = []
    
    if analysis_mode == "General Document":
        st.sidebar.markdown("<h4 style='color: #94A3B8;'>General Features</h4>", unsafe_allow_html=True)
        if st.sidebar.checkbox("Document Summary", key="cb_general_summary", value=True):
            selected_features.append("general_summary")
        if st.sidebar.checkbox("Key Points Extraction", key="cb_general_key_points"):
            selected_features.append("general_key_points")
        if st.sidebar.checkbox("Glossary Generation", key="cb_general_glossary"):
            selected_features.append("general_glossary")
        if st.sidebar.checkbox("Questions & Answers", key="cb_general_questions"):
            selected_features.append("general_questions")
        if st.sidebar.checkbox("Simplified Explanation", key="cb_general_explanation"):
            selected_features.append("general_explanation")
            
    elif analysis_mode == "Business Document":
        st.sidebar.markdown("<h4 style='color: #94A3B8;'>Business Features</h4>", unsafe_allow_html=True)
        if st.sidebar.checkbox("Business Summary", key="cb_business_summary", value=True):
            selected_features.append("business_summary")
        if st.sidebar.checkbox("Functional Requirements", key="cb_business_functional_reqs"):
            selected_features.append("business_functional_reqs")
        if st.sidebar.checkbox("Non-functional Requirements", key="cb_business_non_functional_reqs"):
            selected_features.append("business_non_functional_reqs")
        if st.sidebar.checkbox("User Stories", key="cb_business_user_stories"):
            selected_features.append("business_user_stories")
        if st.sidebar.checkbox("Acceptance Criteria", key="cb_business_acceptance_criteria"):
            selected_features.append("business_acceptance_criteria")
        if st.sidebar.checkbox("Risk Identification", key="cb_business_risks"):
            selected_features.append("business_risks")
        if st.sidebar.checkbox("Business Glossary", key="cb_business_glossary"):
            selected_features.append("business_glossary")
            
    st.sidebar.markdown("---")
    st.sidebar.markdown("**📜 Recent Analyses**")
    hm = HistoryManager()
    history_files = hm.get_history_list()
    
    load_history_clicked = False
    selected_history_file = None
    
    if history_files:
        # Create a scrollable container or just list buttons directly
        for file, display in history_files:
            # We use 'tertiary' or default type so they look like flat list items
            if st.sidebar.button(display, key=file, use_container_width=True):
                load_history_clicked = True
                selected_history_file = file
    else:
        st.sidebar.caption("No history found.")
            
    st.sidebar.markdown("<br><br><br>", unsafe_allow_html=True)
    st.sidebar.markdown("""
        <div style='text-align: center; color: #64748B; font-size: 0.85rem;'>
            v2.1.0 • Built with Streamlit
        </div>
    """, unsafe_allow_html=True)
            
    return analysis_mode, selected_features, selected_model, load_history_clicked, selected_history_file
