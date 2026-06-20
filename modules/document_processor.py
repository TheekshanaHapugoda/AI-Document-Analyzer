import io
from pypdf import PdfReader
import docx

def get_document_info(file_stream: io.BytesIO, filename: str) -> dict:
    """Extracts text and metrics from a PDF or DOCX file stream."""
    try:
        text = ""
        num_pages = 0
        
        if filename.lower().endswith('.pdf'):
            reader = PdfReader(file_stream)
            num_pages = len(reader.pages)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        elif filename.lower().endswith('.docx'):
            doc = docx.Document(file_stream)
            text = "\n".join([para.text for para in doc.paragraphs])
            num_pages = "N/A" # DOCX doesn't provide exact page count via python-docx
        else:
            raise ValueError("Unsupported file format. Please upload a PDF or DOCX file.")
            
        cleaned_text = text.strip()
        if not cleaned_text:
            raise ValueError(
                "The uploaded document contains no extractable text. "
                "It might be empty, password-protected, or image-only."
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
        raise Exception(f"Error processing document: {str(e)}")

