import streamlit as st

def inject_custom_css():
    st.markdown("""
        <style>
        /* Base page resets & padding adjustments */
        .block-container {
            padding-bottom: 5rem !important; /* Make room for footer */
            max-width: 1400px !important;
        }

        /* Aggressive Typography Rescaling */
        html, body, [class*="css"] {
            font-size: 18px !important;
        }
        
        /* Analysis Text (Inside expanders and general markdown) */
        .stMarkdown p, .stMarkdown li, .stMarkdown td {
            font-size: 1.3rem !important;
            line-height: 1.8 !important;
            color: #E2E8F0 !important;
        }
        
        /* Metric Cards Glassmorphism */
        div[data-testid="metric-container"] {
            background-color: #111A3E;
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 12px;
            padding: 20px 25px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.4);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        div[data-testid="metric-container"]:hover {
            transform: translateY(-4px);
            box-shadow: 0 8px 16px rgba(16, 185, 129, 0.3);
            border-color: rgba(16, 185, 129, 0.8);
        }

        /* Custom Main Header (Inline, not fixed) */
        .custom-header {
            margin-bottom: 2rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid #10B981;
            display: flex;
            align-items: center;
        }
        
        .custom-header h2 {
            margin: 0;
            padding: 0;
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(90deg, #10B981, #34D399);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Prevent Sidebar from being collapsed */
        [data-testid="stSidebarCollapseButton"] {
            display: none !important;
        }

        /* Hide right-side header elements cleanly */
        .stDeployButton, [data-testid="stToolbar"] {
            display: none !important;
        }

        /* Custom Footer */
        .custom-footer {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            height: 50px;
            background: #0A1128;
            border-top: 1px solid rgba(16, 185, 129, 0.2);
            z-index: 99999;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #94A3B8;
            font-size: 1rem;
        }

        /* Expander Titles */
        .st-emotion-cache-p5msec, .st-emotion-cache-1y4p8pa, .streamlit-expanderHeader {
            font-size: 1.4rem !important;
            color: #10B981 !important;
            font-weight: 700;
            padding: 1rem !important;
        }

        /* Topic Banners */
        .topic-banner {
            background: linear-gradient(90deg, rgba(17,26,62,1) 0%, rgba(10,17,40,1) 100%);
            border-left: 5px solid #10B981;
            padding: 15px 20px;
            margin: 20px 0;
            border-radius: 0 8px 8px 0;
            font-size: 1.6rem;
            font-weight: bold;
            color: #FFFFFF;
            box-shadow: 0 2px 4px rgba(0,0,0,0.2);
        }
        </style>
    """, unsafe_allow_html=True)

def render_layout():
    inject_custom_css()
    
    # Render Sticky Header
    st.markdown("""
        <div class="custom-header">
            <h2>📄 AI Document Analyzer</h2>
        </div>
    """, unsafe_allow_html=True)
    
    # Render Footer
    st.markdown("""
        <div class="custom-footer">
            <span>Powered by Gemini AI | Advanced Document Insights</span>
        </div>
    """, unsafe_allow_html=True)

def display_topic_header(title: str):
    st.markdown(f'<div class="topic-banner">{title}</div>', unsafe_allow_html=True)

def display_result(title: str, content: str):
    with st.expander(f"📌 {title}", expanded=True):
        st.markdown(content)
        
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = {}
    st.session_state.analysis_results[title] = content

def display_workflow_indicator(current_step: int):
    steps = ["Upload Document", "Select Analysis", "AI Processing", "Download Reports"]
    
    html = '<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 30px; background: #111A3E; padding: 20px 30px; border-radius: 8px; border: 1px solid rgba(16, 185, 129, 0.2);">'
    
    for i, step in enumerate(steps):
        step_num = i + 1
        
        if step_num < current_step:
            # Completed
            color = "#10B981"
            icon = "✓"
            text_color = "#E2E8F0"
        elif step_num == current_step:
            # Active
            color = "#10B981"
            icon = "●"
            text_color = "#10B981"
        else:
            # Pending
            color = "#475569"
            icon = "○"
            text_color = "#64748B"
            
        html += f'''
            <div style="display: flex; align-items: center; flex: 1; justify-content: center; min-width: 120px;">
                <div style="color: {color}; font-size: 1.2rem; font-weight: bold; margin-right: 8px;">{icon}</div>
                <div style="color: {text_color}; font-weight: {'bold' if step_num == current_step else 'normal'}; font-size: 0.95rem;">{step}</div>
            </div>
        '''
        
        if i < len(steps) - 1:
            line_color = "#10B981" if step_num < current_step else "#334155"
            html += f'<div style="height: 3px; flex: 1; background-color: {line_color}; margin: 0 15px; border-radius: 2px;"></div>'
            
    html += '</div>'
    return html
