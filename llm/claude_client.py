import os
from anthropic import Anthropic
from typing import Optional

class ClaudeClient:
    """Wrapper pour Claude Haiku API (Analyse et Stratégie)."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY non configurée")
        self.client = Anthropic(api_key=self.api_key)

    def query(self, system_prompt: str, user_prompt: str, model: str = "claude-3-haiku-20240307") -> str:
        try:
            message = self.client.messages.create(
                model=model,
                max_tokens=4096,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3
            )
            return message.content[0].text
        except Exception as e:
            return f"Erreur Claude API: {str(e)}"
