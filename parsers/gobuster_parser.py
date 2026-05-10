import re
from typing import Dict, Any, List

class GobusterParser:
    """Parse l'output Gobuster (directory scanning)."""
    
    def parse(self, output: str) -> Dict[str, Any]:
        results = {"found": [], "total": 0}
        
        # Regex pour matcher les lignes comme : /admin (Status: 301) [Size: 178]
        matches = re.findall(r"(/[^\s]+)\s+\(Status:\s+(\d+)\)\s+\[Size:\s+(\d+)\]", output)
        
        for path, status, size in matches:
            results["found"].append({
                "path": path,
                "status": status,
                "size": size
            })
            
        results["total"] = len(results["found"])
        return results
