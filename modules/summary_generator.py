from modules.gemini_service import GeminiService

class SummaryGenerator:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def generate_general_summary(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("general_summary_prompt.txt", document_text)
        
    def generate_business_summary(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_summary_prompt.txt", document_text)
