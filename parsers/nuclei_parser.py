import re
from typing import Dict, Any

class NucleiParser:
    def parse(self, output: str) -> Dict[str, Any]:
        results = {"matches": []}
        
        # Match nuclei output lines: [template-id] [severity] [url]
        matches = re.findall(r"\[([^\]]+)\]\s+\[([^\]]+)\]\s+\[([^\]]+)\]", output)
        
        for template, severity, url in matches:
            results["matches"].append({
                "template": template,
                "severity": severity,
                "url": url
            })
            
        return results
