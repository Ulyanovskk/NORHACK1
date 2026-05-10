import json
import os
from datetime import datetime
from typing import Any, Dict, List

class SessionManager:
    """Gère la mémoire contextuelle de la cible et l'historique de la session."""
    
    def __init__(self, filepath: str = "session.json"):
        self.filepath = filepath
        self.data = self._load_session()

    def _load_session(self) -> Dict[str, Any]:
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return self._get_default_structure()
        return self._get_default_structure()

    def _get_default_structure(self) -> Dict[str, Any]:
        return {
            "target": None,
            "start_time": datetime.now().isoformat(),
            "ports": {},
            "services": [],
            "vulnerabilities": [],
            "history": [],
            "metadata": {
                "os": None,
                "hostname": None
            }
        }

    def update_target(self, target: str):
        if self.data["target"] != target:
            # Reset if target changes or initialize
            self.data["target"] = target
            self.save()

    def add_finding(self, tool: str, finding_type: str, data: Any):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "tool": tool,
            "type": finding_type,
            "data": data
        }
        self.data["history"].append(entry)
        
        # Smart updates based on finding type
        if finding_type == "port_scan":
            self.data["ports"].update(data.get("ports", {}))
        elif finding_type == "vulnerability":
            self.data["vulnerabilities"].append(data)
            
        self.save()

    def get_context(self) -> str:
        """Retourne une représentation textuelle du contexte pour le LLM."""
        context = f"Target: {self.data['target']}\n"
        if self.data['ports']:
            context += f"Open Ports: {', '.join(map(str, self.data['ports'].keys()))}\n"
        if self.data['vulnerabilities']:
            context += f"Detected Vulns: {len(self.data['vulnerabilities'])}\n"
        return context

    def save(self):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4)
