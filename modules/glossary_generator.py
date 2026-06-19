from modules.gemini_service import GeminiService

class GlossaryGenerator:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def generate_general_glossary(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("general_glossary_prompt.txt", document_text)
        
    def generate_business_glossary(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_glossary_prompt.txt", document_text)
