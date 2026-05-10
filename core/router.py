import json
import os
from typing import Literal

class LLMRouter:
    """Décide quel LLM utiliser selon la tâche."""
    
    def __init__(self, config_path: str = "config/settings.json"):
        with open(config_path, 'r') as f:
            self.settings = json.load(f)
        self.routing_rules = self.settings.get("routing", {})

    def route(self, task_type: str) -> Literal["claude", "deepseek"]:
        """
        Détermine le client LLM approprié.
        - Claude Haiku: Analyse rapide, stratégie, parsing complexe.
        - DeepSeek V3: Génération de payloads, vecteurs d'exploitation précis.
        """
        # Fallback to claude if not specified
        clients = self.routing_rules.get(task_type, ["claude"])
        return clients[0] if clients else "claude"

    def get_prompt_path(self, task_type: str) -> str:
        mapping = {
            "analysis": "llm/prompts/analyze_nmap.txt",
            "web_recon": "llm/prompts/analyze_web.txt",
            "exploit": "llm/prompts/exploit_suggest.txt",
            "payload": "llm/prompts/payload_gen.txt",
            "system": "llm/prompts/system_pentest.txt"
        }
        return mapping.get(task_type, "llm/prompts/system_pentest.txt")
