import os
import time
from google import genai
from config.config import Config

class GeminiService:
    def __init__(self, model_id: str = None):
        if not Config.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in .env file.")
        
        self.client = genai.Client(api_key=Config.GEMINI_API_KEY)
        self.model_id = model_id or Config.DEFAULT_MODEL
        
    def _load_prompt(self, prompt_filename: str) -> str:
        prompt_path = os.path.join(Config.PROMPTS_DIR, prompt_filename)
        try:
            with open(prompt_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            raise Exception(f"Error loading prompt file '{prompt_filename}': {str(e)}")
            
    def generate_content_from_file(self, prompt_filename: str, document_text: str) -> str:
        prompt_text = self._load_prompt(prompt_filename)
        return self.generate_content(prompt_text, document_text)
    
    def generate_content(self, prompt: str, document_text: str = None) -> str:
        """Generates content using the Gemini model with a retry mechanism for transient errors."""
        full_prompt = prompt
        if document_text:
            full_prompt = f"Document Content:\n{document_text}\n\nTask:\n{prompt}"
            
        max_retries = 3
        backoff_seconds = 2
        
        for attempt in range(max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model_id,
                    contents=full_prompt,
                )
                return response.text
            except Exception as e:
                err_msg = str(e)
                # Check if error is transient (e.g. 503 Service Unavailable, 429 Rate Limit/Quota, High Demand)
                is_transient = any(
                    msg in err_msg.upper() 
                    for msg in ["503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "LIMIT", "TEMPORARY", "HIGH DEMAND", "OVERLOADED"]
                )
                
                if is_transient and attempt < max_retries - 1:
                    time.sleep(backoff_seconds * (2 ** attempt))
                    continue
                raise Exception(f"Error communicating with Gemini API: {err_msg}")

