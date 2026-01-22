import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        self.api_key = os.getenv("LLM_API_KEY")
        self.provider = os.getenv("LLM_PROVIDER", "gemini")
        
        if self.provider == "gemini":
            if not self.api_key:
                print("Warning: LLM_API_KEY not found in environment variables.")
                self.model = None
            else:
                print(f"Loading Gemini with API Key: {self.api_key[:5]}... (masked)")
                try:
                    genai.configure(api_key=self.api_key)
                    self.model = genai.GenerativeModel('gemini-flash-latest')
                    print("Gemini model initialized successfully.")
                except Exception as e:
                    print(f"Error initializing Gemini: {e}")
                    self.model = None
        else:
             print(f"Warning: Unsupported provider {self.provider}")
             self.model = None

    def generate_response(self, prompt: str, context: str = "") -> str:
        """
        Generates a response from the LLM.
        """
        if not self.model:
            return "Error: LLM not configured correctly. Please check .env file."

        try:
            system_instruction = (
                "You are a specialized Healthcare Assistant. Your goal is to provide accurate, helpful, and safe "
                "health-related information. If a user asks about non-health topics (like e-commerce, sports, coding), "
                "politely redirect them to ask about health. Always advise users to consult a professional doctor "
                "for serious conditions. Do not diagnose serious illnesses definitively."
            )
            full_prompt = f"{system_instruction}\n\nContext: {context}\n\nUser: {prompt}\n\nResponse:"
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"Error communicating with LLM: {str(e)}"

llm_service = LLMService()
