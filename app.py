import streamlit as st
import os
from dotenv import load_dotenv

# Core configurations and modules
from config.config import Config
from modules.document_processor import extract_text_from_pdf
from modules.gemini_service import GeminiService

# Feature modules
from modules.summary_generator import SummaryGenerator
from modules.glossary_generator import GlossaryGenerator
from modules.general_analyzer import GeneralAnalyzer
from modules.business_analysis.requirement_analyzer import RequirementAnalyzer
from modules.business_analysis.user_story_generator import UserStoryGenerator
from modules.business_analysis.acceptance_generator import AcceptanceCriteriaGenerator
from modules.business_analysis.risk_analyzer import RiskAnalyzer

# UI components
from ui.components import render_header, display_result
from ui.sidebar import render_sidebar

# Page configuration
st.set_page_config(page_title="AI Document Analyzer", page_icon="📄", layout="wide")

def initialize_clients(model_id=None):
    try:
        llm_client = GeminiService(model_id=model_id)
        return llm_client
    except Exception as e:
        st.error(f"Initialization Error: {e}")
        st.stop()

def main():
    # Load env vars safely
    load_dotenv()
    
    render_header()
    
    api_key_missing = not Config.GEMINI_API_KEY or Config.GEMINI_API_KEY == "your_gemini_api_key_here"
    
    if api_key_missing:
        st.warning("⚠️ Please set your GEMINI_API_KEY in the `.env` file to perform analysis. You can explore the UI in the meantime!")
        
    analysis_mode, selected_features, selected_model = render_sidebar()
    
    uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])
    
    if uploaded_file is not None:
        if st.button("Analyze Document", type="primary"):
            if api_key_missing:
                st.error("Cannot analyze document: Gemini API Key is missing. Please add it to your .env file.")
                st.stop()
                
            llm_client = initialize_clients(model_id=selected_model)

            
            # Initialize Generators/Analyzers
            summary_gen = SummaryGenerator(llm_client)
            glossary_gen = GlossaryGenerator(llm_client)
            general_analyzer = GeneralAnalyzer(llm_client)
            req_analyzer = RequirementAnalyzer(llm_client)
            user_story_gen = UserStoryGenerator(llm_client)
            acceptance_gen = AcceptanceCriteriaGenerator(llm_client)
            risk_analyzer = RiskAnalyzer(llm_client)

            with st.spinner("Processing PDF..."):
                try:
                    document_text = extract_text_from_pdf(uploaded_file)
                    st.success("PDF successfully processed!")
                except Exception as e:
                    st.error(f"Failed to process PDF: {e}")
                    st.stop()
            
            if not selected_features:
                st.warning("Please select at least one analysis feature from the sidebar.")
                st.stop()
                
            st.markdown("---")
            st.subheader("Analysis Results")
            
            with st.spinner("Generating insights..."):
                for feature in selected_features:
                    try:
                        if feature == "general_summary":
                            res = summary_gen.generate_general_summary(document_text)
                            display_result("Document Summary", res)
                        elif feature == "general_key_points":
                            res = general_analyzer.extract_key_points(document_text)
                            display_result("Key Points", res)
                        elif feature == "general_glossary":
                            res = glossary_gen.generate_general_glossary(document_text)
                            display_result("Glossary", res)
                        elif feature == "general_questions":
                            res = general_analyzer.generate_questions(document_text)
                            display_result("Questions & Answers", res)
                        elif feature == "general_explanation":
                            res = general_analyzer.explain_simply(document_text)
                            display_result("Simplified Explanation", res)
                            
                        elif feature == "business_summary":
                            res = summary_gen.generate_business_summary(document_text)
                            display_result("Business Summary", res)
                        elif feature == "business_functional_reqs":
                            res = req_analyzer.extract_functional_reqs(document_text)
                            display_result("Functional Requirements", res)
                        elif feature == "business_non_functional_reqs":
                            res = req_analyzer.extract_non_functional_reqs(document_text)
                            display_result("Non-functional Requirements", res)
                        elif feature == "business_user_stories":
                            res = user_story_gen.generate_user_stories(document_text)
                            display_result("User Stories", res)
                        elif feature == "business_acceptance_criteria":
                            res = acceptance_gen.generate_acceptance_criteria(document_text)
                            display_result("Acceptance Criteria", res)
                        elif feature == "business_risks":
                            res = risk_analyzer.identify_risks(document_text)
                            display_result("Identified Risks", res)
                        elif feature == "business_glossary":
                            res = glossary_gen.generate_business_glossary(document_text)
                            display_result("Business Terminology Glossary", res)
                            
                    except Exception as e:
                        st.error(f"Error executing feature '{feature}': {e}")

if __name__ == "__main__":
    main()
