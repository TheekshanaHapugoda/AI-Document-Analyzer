from modules.gemini_service import GeminiService

class AcceptanceCriteriaGenerator:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def generate_acceptance_criteria(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_acceptance_criteria_prompt.txt", document_text)
