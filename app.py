import streamlit as st
import os
import time
from dotenv import load_dotenv

# Core configurations and modules
from config.config import Config
from modules.document_processor import get_document_info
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
from ui.components import render_layout, display_topic_header, display_result, display_workflow_indicator
from ui.sidebar import render_sidebar
from modules.report_generator import ReportGenerator
from modules.history_manager import HistoryManager

# Page configuration
st.set_page_config(page_title="AI Document Analyzer", page_icon="📄", layout="wide", initial_sidebar_state="expanded")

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
    
    render_layout()
    
    workflow_placeholder = st.empty()
    
    # Determine initial workflow step
    current_step = 1
    if "analysis_results" in st.session_state and st.session_state.analysis_results:
        current_step = 4
    elif "current_file" in st.session_state and st.session_state.current_file:
        current_step = 2
        
    workflow_placeholder.markdown(display_workflow_indicator(current_step), unsafe_allow_html=True)
    
    api_key_missing = not Config.GEMINI_API_KEY or Config.GEMINI_API_KEY == "your_gemini_api_key_here"
    
    if api_key_missing:
        st.warning("⚠️ Please set your GEMINI_API_KEY in the `.env` file to perform analysis. You can explore the UI in the meantime!")
        
    analysis_mode, selected_features, selected_model, load_history_clicked, selected_history_file = render_sidebar()
    
    analyzed_now = False
    
    if load_history_clicked and selected_history_file:
        hm = HistoryManager()
        data = hm.load_analysis(selected_history_file)
        if data:
            st.session_state.analysis_results = data.get("results", {})
            st.success(f"✅ Loaded past analysis for: {data.get('document_name')}")
            
    uploaded_file = st.file_uploader("Upload a document (PDF or DOCX)", type=["pdf", "docx"])
    
    if uploaded_file is not None:
        # Parse PDF metrics using session state to prevent reprocessing on every interaction
        if "current_file" not in st.session_state or st.session_state.current_file != uploaded_file.name:
            with st.spinner("Parsing Document and extracting metadata..."):
                try:
                    st.session_state.doc_info = get_document_info(uploaded_file, uploaded_file.name)
                    st.session_state.current_file = uploaded_file.name
                except Exception as e:
                    st.error(f"❌ Failed to process document: {e}")
                    st.stop()
        
        doc_info = st.session_state.doc_info
        
        # Display document statistics
        display_topic_header("📊 Document Information")
        col1, col2, col3 = st.columns(3)
        col1.metric("Pages", doc_info["page_count"])
        col2.metric("Words", f"{doc_info['word_count']:,}")
        col3.metric("Characters", f"{doc_info['char_count']:,}")
        
        MAX_SAFE_CHARS = 150000
        document_text = doc_info["text"]
        
        # Warn and truncate if file exceeds safety thresholds
        if doc_info["char_count"] > MAX_SAFE_CHARS:
            st.warning(
                f"⚠️ **Large Document Warning**: This document contains {doc_info['char_count']:,} characters, "
                f"which exceeds our optimal context threshold of {MAX_SAFE_CHARS:,} characters. "
                f"To ensure reliable API processing and avoid token rate limits, we will analyze the "
                f"first {MAX_SAFE_CHARS:,} characters (~{MAX_SAFE_CHARS // 5:,} words) of the document."
            )
            document_text = doc_info["text"][:MAX_SAFE_CHARS]
        else:
            st.success("📄 Document successfully loaded and validated.")
            
        if st.button("Analyze Document", type="primary"):
            workflow_placeholder.markdown(display_workflow_indicator(3), unsafe_allow_html=True)
            analyzed_now = True
            st.session_state.analysis_results = {} # Reset results for new run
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
            
            if not selected_features:
                st.warning("Please select at least one analysis feature from the sidebar.")
                st.stop()
                
            display_topic_header("🚀 Analysis Results")
            
            for feature in selected_features:
                feature_name = feature.replace('_', ' ').title()
                with st.spinner(f"Generating {feature_name}..."):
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
                        err_msg = str(e)
                        # Friendly formatted error messages with troubleshooting advice
                        if any(msg in err_msg.upper() for msg in ["503", "UNAVAILABLE", "OVERLOADED", "HIGH DEMAND"]):
                            st.error(
                                f"❌ **Failed to generate {feature_name}**\n\n"
                                f"**Reason**: The Gemini API service is currently overloaded. "
                                f"Please try running the analysis again in a few moments, or switch to a different "
                                f"model (like `gemini-2.0-flash`) in the left configuration panel."
                            )
                        elif any(msg in err_msg.upper() for msg in ["429", "RESOURCE_EXHAUSTED", "LIMIT"]):
                            st.error(
                                f"❌ **Failed to generate {feature_name}**\n\n"
                                f"**Reason**: API rate limit or quota exceeded. "
                                f"Please wait a minute before retrying, or switch to another model."
                            )
                        elif any(msg in err_msg.upper() for msg in ["400", "APIKEY", "KEY", "INVALID"]):
                            st.error(
                                f"❌ **Failed to generate {feature_name}**\n\n"
                                f"**Reason**: Invalid Gemini API Key or authentication error. "
                                f"Please double-check your API key credentials in the `.env` file."
                            )
                        else:
                            st.error(
                                f"❌ **Failed to generate {feature_name}**\n\n"
                                f"**Details**: {err_msg}"
                            )
                    
                    # Add a delay between API calls to prevent hitting Gemini rate limits
                    time.sleep(6)
            
            workflow_placeholder.markdown(display_workflow_indicator(4), unsafe_allow_html=True)
            
            # Save the results to history after a successful run
            if st.session_state.get('analysis_results'):
                hm = HistoryManager()
                hm.save_analysis(uploaded_file.name, st.session_state.analysis_results)
                
    if st.session_state.get('analysis_results'):
        if not analyzed_now:
            display_topic_header("🚀 Analysis Results")
            for title, content in st.session_state.analysis_results.items():
                display_result(title, content)
                
        st.markdown("<br>", unsafe_allow_html=True)
        display_topic_header("📥 Download Reports")
        st.markdown("Your document analysis is complete! Download the full report in your preferred format below.")
        
        col1, col2 = st.columns(2)
        
        with st.spinner("Preparing DOCX report..."):
            docx_bytes = ReportGenerator.generate_docx(st.session_state.analysis_results)
            col1.download_button(
                label="📄 Download as DOCX",
                data=docx_bytes,
                file_name="AI_Document_Analysis.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True
            )
            
        with st.spinner("Preparing PDF report..."):
            pdf_bytes = bytes(ReportGenerator.generate_pdf(st.session_state.analysis_results))
            col2.download_button(
                label="📕 Download as PDF",
                data=pdf_bytes,
                file_name="AI_Document_Analysis.pdf",
                mime="application/pdf",
                use_container_width=True
            )

if __name__ == "__main__":
    main()
