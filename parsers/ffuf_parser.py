import re
from typing import Dict, Any

class FfufParser:
    def parse(self, output: str) -> Dict[str, Any]:
        results = {"results": []}
        
        # Match ffuf output lines
        # Example: [Status: 200, Size: 149, Words: 13, Lines: 8, Duration: 41ms]
        #         | FUZZ: admin
        matches = re.findall(r"\[Status:\s+(\d+),\s+Size:\s+(\d+),.*\]\n\s+\|\s+FUZZ:\s+([^\n]+)", output)
        
        for status, size, fuzz in matches:
            results["results"].append({
                "payload": fuzz.strip(),
                "status": status,
                "size": size
            })
            
        return results
