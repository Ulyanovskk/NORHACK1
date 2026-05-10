import re
from typing import Dict, Any, Optional
from parsers.nmap_parser import NmapParser
from parsers.gobuster_parser import GobusterParser
from parsers.generic_parser import GenericParser

class OutputAnalyzer:
    """Détecte l'outil utilisé et parse l'output."""
    
    def __init__(self):
        self.parsers = {
            "nmap": NmapParser(),
            "gobuster": GobusterParser(),
            # Les autres seront ajoutés dynamiquement ou via import
        }
        self.generic = GenericParser()

    def identify_tool(self, output: str) -> str:
        """Identifie l'outil à partir de l'output brut."""
        if "Nmap scan report" in output or "<?xml" in output and "nmaprun" in output:
            return "nmap"
        if "gobuster" in output.lower() or "Found:" in output:
            return "gobuster"
        if "nikto" in output.lower() and "Target IP" in output:
            return "nikto"
        if "sqlmap" in output.lower() and "---" in output:
            return "sqlmap"
        return "generic"

    def analyze(self, output: str, tool_hint: Optional[str] = None) -> Dict[str, Any]:
        tool = tool_hint or self.identify_tool(output)
        parser = self.parsers.get(tool, self.generic)
        
        try:
            parsed_data = parser.parse(output)
            return {
                "tool": tool,
                "data": parsed_data,
                "success": True
            }
        except Exception as e:
            return {
                "tool": tool,
                "error": str(e),
                "success": False,
                "raw": output[:500] # Fallback limited raw
            }
