from modules.gemini_service import GeminiService

class GeneralAnalyzer:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def extract_key_points(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("general_key_points_prompt.txt", document_text)

    def generate_questions(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("general_questions_prompt.txt", document_text)

    def explain_simply(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("general_explanation_prompt.txt", document_text)
