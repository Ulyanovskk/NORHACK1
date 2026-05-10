import os
from openai import OpenAI
from typing import Optional

class DeepSeekClient:
    """Wrapper pour DeepSeek V3 API (Payloads et Exploitation)."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY non configurée")
        
        # DeepSeek utilise une interface compatible OpenAI
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://api.deepseek.com/v1"
        )

    def query(self, system_prompt: str, user_prompt: str, model: str = "deepseek-chat") -> str:
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=4096
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Erreur DeepSeek API: {str(e)}"
