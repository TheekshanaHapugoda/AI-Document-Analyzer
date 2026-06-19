from modules.gemini_service import GeminiService

class RequirementAnalyzer:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def extract_functional_reqs(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_functional_req_prompt.txt", document_text)

    def extract_non_functional_reqs(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_non_functional_req_prompt.txt", document_text)
