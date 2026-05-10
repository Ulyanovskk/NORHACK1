import re
from typing import Dict, Any

class NiktoParser:
    def parse(self, output: str) -> Dict[str, Any]:
        results = {"vulnerabilities": [], "target": None}
        
        target_match = re.search(r"Target IP:\s+([^\s]+)", output)
        if target_match:
            results["target"] = target_match.group(1)
            
        # Match OSVDB or other findings
        findings = re.findall(r"\+\s+([^\n]+)", output)
        results["vulnerabilities"] = findings
        
        return results
