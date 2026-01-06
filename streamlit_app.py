"""
Streamlit web interface for Drug-Drug Interaction Checker
"""

import streamlit as st
import sys
import os
from dotenv import load_dotenv
from src.interaction_checker import DrugInteractionChecker
import json

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Drug-Drug Interaction Checker",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .interaction-box {
        border-left: 4px solid #ff6b6b;
        padding: 1rem;
        margin: 1rem 0;
        background-color: #fff5f5;
        border-radius: 5px;
    }
    .severity-major {
        color: #dc3545;
        font-weight: bold;
    }
    .severity-moderate {
        color: #ffc107;
        font-weight: bold;
    }
    .severity-minor {
        color: #28a745;
        font-weight: bold;
    }
    .disclaimer-box {
        background-color: #fff3cd;
        border: 1px solid #ffc107;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'checker' not in st.session_state:
    with st.spinner('Initializing Drug Interaction Checker...'):
        openai_key = os.getenv('OPENAI_API_KEY')
        use_openai = openai_key is not None and openai_key.strip() != ""
        st.session_state.checker = DrugInteractionChecker(
            openai_api_key=openai_key,
            use_openai=use_openai
        )
        st.session_state.rag_enabled = use_openai

# Header
st.markdown('<div class="main-header">💊 Drug-Drug Interaction Checker</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    # API Key status
    if st.session_state.rag_enabled:
        st.success("✅ OpenAI RAG Enabled")
    else:
        st.info("ℹ️ Using Fallback Mode (No API Key)")
        st.caption("Add OPENAI_API_KEY to .env for enhanced explanations")
    
    st.markdown("---")
    
    # Include indirect interactions
    include_indirect = st.checkbox("Include Indirect Interactions", value=False)
    st.caption("Find interactions through intermediate drugs")
    
    st.markdown("---")
    
    # About section
    st.header("ℹ️ About")
    st.markdown("""
    This tool checks for potential drug-drug interactions using:
    - **Graph Analysis** (NetworkX)
    - **RAG System** (LangChain + FAISS)
    
    **Note**: This is for educational purposes only.
    Always consult healthcare professionals.
    """)
    
    st.markdown("---")
    
    # View statistics
    if st.button("📊 View Graph Statistics"):
        stats = st.session_state.checker.get_graph_statistics()
        st.json(stats)

# Main content
st.markdown("### Enter Medications to Check")

# Input methods
input_method = st.radio(
    "Input Method:",
    ["Comma-separated list", "One per line"],
    horizontal=True
)

if input_method == "Comma-separated list":
    medications_input = st.text_input(
        "Medications:",
        placeholder="e.g., Aspirin, Warfarin, Ibuprofen",
        help="Enter drug names separated by commas"
    )
    if medications_input:
        medications = [med.strip() for med in medications_input.split(",") if med.strip()]
else:
    medications_input = st.text_area(
        "Medications (one per line):",
        placeholder="Aspirin\nWarfarin\nIbuprofen",
        help="Enter one drug name per line"
    )
    if medications_input:
        medications = [med.strip() for med in medications_input.split("\n") if med.strip()]

# Check button
if st.button("🔍 Check Interactions", type="primary", use_container_width=True):
    if not medications:
        st.error("⚠️ Please enter at least one medication.")
    else:
        with st.spinner('Checking for interactions...'):
            try:
                result = st.session_state.checker.check_medications(
                    medications,
                    include_indirect=include_indirect
                )
                
                # Display results
                st.markdown("---")
                st.markdown("## 📋 Results")
                
                # Professional Summary Dashboard
                st.markdown("""
                <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 2rem; border-radius: 10px; color: white; margin-bottom: 2rem;'>
                    <h2 style='color: white; margin-top: 0;'>📊 Analysis Summary</h2>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Medications Analyzed", len(result['medications_checked']), 
                             delta=None, delta_color="normal")
                with col2:
                    st.metric("Interactions Detected", result['total_interactions_found'],
                             delta=None, delta_color="inverse" if result['total_interactions_found'] > 0 else "normal")
                with col3:
                    st.metric("Database Size", result['graph_stats']['num_drugs'])
                with col4:
                    st.metric("Graph Density", f"{result['graph_stats']['density']:.2%}")
                
                # Show medications checked
                st.markdown("#### 📋 Medications Analyzed")
                meds_display = ", ".join([f"**{med}**" for med in result['medications_checked']])
                st.markdown(meds_display)
                
                # Direct interactions
                if result['direct_interactions']:
                    st.markdown("### 🚨 Direct Drug Interactions Detected")
                    
                    for i, interaction in enumerate(result['direct_interactions'], 1):
                        # Determine severity badge
                        severity = interaction['severity']
                        if severity == 'Major':
                            severity_badge = "🔴 **MAJOR RISK**"
                            severity_color = "#dc3545"
                        elif severity == 'Moderate':
                            severity_badge = "🟡 **MODERATE RISK**"
                            severity_color = "#ffc107"
                        else:
                            severity_badge = "🟢 **MINOR RISK**"
                            severity_color = "#28a745"
                        
                        # Create professional interaction card
                        st.markdown(f"""
                        <div style='border-left: 5px solid {severity_color}; padding: 1.5rem; margin: 1rem 0; 
                        background-color: #f8f9fa; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);'>
                            <h3 style='color: {severity_color}; margin-top: 0;'>
                                Interaction #{i}: {interaction['drug1']} + {interaction['drug2']}
                            </h3>
                            <p style='font-size: 1.1em; font-weight: bold;'>{severity_badge}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Detailed information in columns
                        col1, col2 = st.columns([1, 1])
                        
                        with col1:
                            st.markdown("#### 📊 Interaction Details")
                            st.markdown(f"**Drug Pair:** {interaction['drug1']} + {interaction['drug2']}")
                            st.markdown(f"**Severity Level:** {severity}")
                            st.markdown(f"**Interaction Type:** {interaction['interaction_type']}")
                        
                        with col2:
                            st.markdown("#### ⚠️ Clinical Significance")
                            if severity == 'Major':
                                st.error("**CRITICAL:** Immediate medical consultation required. High risk of adverse effects.")
                            elif severity == 'Moderate':
                                st.warning("**CAUTION:** Medical monitoring recommended. Moderate risk of adverse effects.")
                            else:
                                st.info("**MONITOR:** Low risk, but medical consultation still advised.")
                        
                        # Mechanism explanation
                        st.markdown("#### 🔬 Pharmacological Mechanism")
                        st.markdown(f"""
                        <div style='background-color: #e7f3ff; padding: 1rem; border-radius: 5px; margin: 1rem 0;'>
                            <p style='margin: 0;'>{interaction['mechanism']}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Full explanation
                        st.markdown("#### 📖 Comprehensive Analysis")
                        st.markdown(interaction['explanation'])
                        
                        st.markdown("---")
                else:
                    st.success("""
                    ### ✅ No Direct Interactions Found
                    
                    **Good News!** No direct drug-drug interactions were detected among the medications you entered.
                    
                    **However, please note:**
                    - This system may not include all known interactions
                    - Individual patient factors are not considered
                    - Always consult with a healthcare professional for personalized medical advice
                    """)
                
                # Indirect interactions
                if result.get('indirect_interactions'):
                    st.markdown("### 🔗 Indirect Interactions")
                    for i, interaction in enumerate(result['indirect_interactions'], 1):
                        with st.expander(
                            f"**{i}. {interaction['drug1']} + {interaction['drug2']}** (via {', '.join(interaction['path'][1:-1])})",
                            expanded=False
                        ):
                            st.markdown(f"**Path:** {' → '.join(interaction['path'])}")
                            st.info(interaction['explanation'])
                
                # Disclaimer
                st.markdown("---")
                st.markdown("### ⚠️ Important Disclaimer")
                st.markdown("""
                <div class="disclaimer-box">
                <strong>Medical Disclaimer:</strong> This information is for educational purposes only and does not constitute medical advice. 
                Always consult with a qualified healthcare professional before making any changes to your medication regimen.
                
                <strong>System Limitations:</strong> This system may not include all known drug interactions. Individual patient factors 
                (age, genetics, comorbidities) are not considered. This tool should not replace professional medical judgment.
                </div>
                """, unsafe_allow_html=True)
                
                # Download results
                st.markdown("---")
                st.download_button(
                    label="📥 Download Results as JSON",
                    data=json.dumps(result, indent=2),
                    file_name="drug_interactions.json",
                    mime="application/json"
                )
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)

# Drug Information Lookup
st.markdown("---")
st.markdown("### 🔍 Lookup Drug Information")

drug_lookup = st.text_input(
    "Enter drug name:",
    placeholder="e.g., Warfarin",
    key="drug_lookup"
)

if st.button("🔍 Lookup Drug", key="lookup_btn"):
    if drug_lookup:
        with st.spinner('Looking up drug information...'):
            try:
                drug_info = st.session_state.checker.get_drug_info(drug_lookup)
                
                if drug_info['found']:
                    st.success(f"✅ Found: {drug_info['drug']}")
                    st.metric("Number of Interactions", drug_info['num_interactions'])
                    
                    if drug_info['interactions']:
                        st.markdown("#### Known Interactions:")
                        for interaction in drug_info['interactions']:
                            with st.expander(
                                f"{interaction['with_drug']} - {interaction['severity']}"
                            ):
                                st.markdown(f"**Type:** {interaction['type']}")
                                st.info(interaction['mechanism'])
                else:
                    st.warning(f"⚠️ {drug_info['message']}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    else:
        st.error("⚠️ Please enter a drug name.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p>Drug-Drug Interaction Checker | Graph + RAG System</p>
    <p><small>For educational purposes only. Always consult healthcare professionals.</small></p>
</div>
""", unsafe_allow_html=True)
