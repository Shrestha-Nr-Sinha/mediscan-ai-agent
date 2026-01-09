import os
from fpdf import FPDF
from docx import Document
from docx.shared import Inches, Pt
import tempfile

def clean_text(text):
    """
    Removes unsupported characters (like emojis) that might break the PDF generator.
    """
    return text.encode('latin-1', 'replace').decode('latin-1')

def generate_pdf(report_text, image_path):
    """Generates a PDF report and returns the file path."""
    pdf = FPDF()
    pdf.add_page()
    
    # 1. Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="AI Radiology Analysis Report", ln=True, align='C')
    pdf.ln(10)
    
    # 2. Add the Image (centered)
    # We assume A4 width is approx 210mm. We center by calculating margins.
    if image_path:
        pdf.image(image_path, x=60, w=90) # x=60 centers it roughly on A4
        pdf.ln(10)
    
    # 3. Disclaimer
    pdf.set_font("Arial", 'I', 10)
    pdf.set_text_color(200, 0, 0) # Red color
    pdf.multi_cell(0, 10, "DISCLAIMER: This AI report is for educational purposes only.")
    pdf.set_text_color(0, 0, 0) # Reset to black
    pdf.ln(5)
    
    # 4. Report Content
    pdf.set_font("Arial", size=11)
    
    # We clean the text to avoid encoding errors with FPDF
    safe_text = clean_text(report_text)
    pdf.multi_cell(0, 7, safe_text)
    
    # 5. Save to temp file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    pdf.output(temp_file.name)
    return temp_file.name

def generate_docx(report_text, image_path):
    """Generates a Word Document (.docx) and returns the file path."""
    doc = Document()
    
    # 1. Header
    doc.add_heading('AI Radiology Analysis Report', 0)
    
    # 2. Disclaimer
    p = doc.add_paragraph()
    runner = p.add_run("DISCLAIMER: This AI report is for educational purposes only.")
    runner.bold = True
    runner.font.color.rgb = None # You can set specific colors if needed
    
    # 3. Add Image
    if image_path:
        doc.add_picture(image_path, width=Inches(4.0))
        last_paragraph = doc.paragraphs[-1] 
        last_paragraph.alignment = 1 # Center alignment
    
    # 4. Report Content
    doc.add_heading('Analysis Results:', level=1)
    doc.add_paragraph(report_text)
    
    # 5. Save to temp file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    doc.save(temp_file.name)
    return temp_file.name