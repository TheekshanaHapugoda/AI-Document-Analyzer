import io
from pypdf import PdfReader

def extract_text_from_pdf(file_stream: io.BytesIO) -> str:
    """Extracts text from a given PDF file stream using PyPDF."""
    try:
        reader = PdfReader(file_stream)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Error processing PDF: {str(e)}")
