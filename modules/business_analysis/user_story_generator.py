from modules.gemini_service import GeminiService

class UserStoryGenerator:
    def __init__(self, gemini_service: GeminiService):
        self.gemini = gemini_service

    def generate_user_stories(self, document_text: str) -> str:
        return self.gemini.generate_content_from_file("business_user_stories_prompt.txt", document_text)
