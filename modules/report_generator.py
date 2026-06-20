import io
import re
from docx import Document
from fpdf import FPDF

class ReportGenerator:
    @staticmethod
    def _clean_markdown(text: str) -> str:
        """Removes basic markdown formatting so it renders cleanly in PDF/DOCX"""
        if not text:
            return ""
        # Remove bolding/italics
        text = re.sub(r'\*\*(.*?)\*\*', r'\1', text) 
        text = re.sub(r'__(.*?)__', r'\1', text)     
        text = re.sub(r'\*(.*?)\*', r'\1', text)     
        text = re.sub(r'_(.*?)_', r'\1', text)       
        # Remove headers
        text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE) 
        return text

    @staticmethod
    def generate_docx(content_dict: dict) -> bytes:
        doc = Document()
        doc.add_heading('AI Document Analyzer Report', 0)
        
        for section_title, content in content_dict.items():
            doc.add_heading(section_title, level=1)
            clean_content = ReportGenerator._clean_markdown(content)
            doc.add_paragraph(clean_content)
            
        byte_io = io.BytesIO()
        doc.save(byte_io)
        return byte_io.getvalue()

    @staticmethod
    def generate_pdf(content_dict: dict) -> bytes:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        # Title
        pdf.set_font("Arial", 'B', size=16)
        pdf.cell(200, 10, txt="AI Document Analyzer Report", ln=True, align='C')
        pdf.ln(10)
        
        for section_title, content in content_dict.items():
            pdf.set_font("Arial", 'B', size=14)
            # Encode/decode to handle any unsupported characters gracefully for FPDF
            safe_title = section_title.encode('latin-1', 'replace').decode('latin-1')
            pdf.cell(200, 10, txt=safe_title, ln=True)
            
            pdf.set_font("Arial", size=11)
            clean_content = ReportGenerator._clean_markdown(content)
            safe_content = clean_content.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 10, txt=safe_content)
            pdf.ln(5)
            
        return bytes(pdf.output())
