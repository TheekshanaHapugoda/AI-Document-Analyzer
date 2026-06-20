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
        cleaned_text = text.strip()
        if not cleaned_text:
            raise ValueError(
                "The uploaded PDF contains no extractable text. "
                "It might be empty, password-protected, or scanned/image-only without an OCR text layer."
            )
        return cleaned_text
    except ValueError:
        raise
    except Exception as e:
        raise Exception(f"Error processing PDF: {str(e)}")

def get_pdf_info(file_stream: io.BytesIO) -> dict:
    """Extracts text and metrics (page count, char count, word count) from a PDF file stream."""
    try:
        reader = PdfReader(file_stream)
        num_pages = len(reader.pages)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        cleaned_text = text.strip()
        if not cleaned_text:
            raise ValueError(
                "The uploaded PDF contains no extractable text. "
                "It might be empty, password-protected, or scanned/image-only without an OCR text layer."
            )
            
        return {
            "text": cleaned_text,
            "page_count": num_pages,
            "char_count": len(cleaned_text),
            "word_count": len(cleaned_text.split())
        }
    except ValueError:
        raise
    except Exception as e:
        raise Exception(f"Error processing PDF: {str(e)}")

