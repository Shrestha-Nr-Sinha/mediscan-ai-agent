import streamlit as st
from PIL import Image
from analysis_agent import analyze_medical_image
from report_generator import generate_pdf, generate_docx # <-- Importing your new tool
import tempfile
import os

# Page Config
st.set_page_config(page_title="AI Radiology Agent", layout="wide", page_icon="🩺")

st.title("🩺 MediScan - AI Radiology Assistant")
st.markdown("### Agentic AI for Medical Imaging Analysis")
st.warning("⚠️ DISCLAIMER: This tool is for educational purposes only. Do not use for actual medical decisions.")

col1, col2 = st.columns([1, 1])

# Initialize session state to keep variables across reruns
if 'analysis_result' not in st.session_state:
    st.session_state['analysis_result'] = None
if 'tmp_img_path' not in st.session_state:
    st.session_state['tmp_img_path'] = None

with col1:
    st.info("Upload an X-Ray, MRI, or Pathology Slide")
    uploaded_file = st.file_uploader("Drag & drop image here", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        # Display Image
        image = Image.open(uploaded_file)
        st.image(image, caption="Patient Scan", use_column_width=True)
        
        # Save temp image for report generation
        # We need to save this to pass the file path to our report generator
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp_img:
            image.save(tmp_img.name)
            st.session_state['tmp_img_path'] = tmp_img.name
        
        # Analyze Button
        if st.button("🔍 Analyze Image", type="primary"):
            with st.spinner("Consulting AI Radiologist..."):
                result = analyze_medical_image(image)
                st.session_state['analysis_result'] = result

with col2:
    st.subheader("📋 Analysis Report")
    
    if st.session_state['analysis_result']:
        # Show the result text
        st.markdown(st.session_state['analysis_result'])
        st.success("Analysis Complete")
        
        st.divider()
        st.subheader("📥 Download Report")
        
        # Create columns for the two download buttons
        d_col1, d_col2 = st.columns(2)
        
        with d_col1:
            # Generate PDF
            pdf_path = generate_pdf(st.session_state['analysis_result'], st.session_state['tmp_img_path'])
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="📄 Download PDF",
                    data=f,
                    file_name="Radiology_Report.pdf",
                    mime="application/pdf"
                )
                
        with d_col2:
            # Generate DOCX
            docx_path = generate_docx(st.session_state['analysis_result'], st.session_state['tmp_img_path'])
            with open(docx_path, "rb") as f:
                st.download_button(
                    label="📝 Download Word",
                    data=f,
                    file_name="Radiology_Report.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
    
    elif uploaded_file is None:
        st.info("Please upload an image to begin analysis.")