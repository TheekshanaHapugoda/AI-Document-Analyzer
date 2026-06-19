from modules.gemini_service import GeminiService

class RiskAnalyzer:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def identify_risks(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_risks_prompt.txt", document_text)
